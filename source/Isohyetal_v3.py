import argparse
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import pandas as pd
from mpl_toolkits.axes_grid1 import make_axes_locatable
import matplotlib.image as mpimg
import requests
from matplotlib.patheffects import withStroke
from scipy.interpolate import Rbf
import geopandas as gpd
import os
import sys
from datetime import datetime, timedelta

# Function to declare the color settings, boundaries, and tick labels
def get_color_settings():
    # Define RGB colors and tick labels as pairs
    # According to NMS Portal 24-Hour Accumulated Rainfall *sym3*
    # http://192.168.60.223/
    # Plan to harmonize observed rainfall data with NMS Portal for Weather Advisory forecast checking
    
    color_label_pairs = [
        {"rgb": "#ffffff", "label": ""},        # White
        {"rgb": "#bcb8b9", "label": "<1.0 (Trace)"}, # Gray
        {"rgb": "#00c2f9", "label": "10 (Light)"}, # Blue
        {"rgb": "#6af88d", "label": "25 (Moderate)"}, # Green
        {"rgb": "#fcfc00", "label": "50 (Heavy)"}, # Yellow
        {"rgb": "#ffab00", "label": "100 (Intense)"}, # Orange
        {"rgb": "#fe0000", "label": "200 (Torrential)"},   # Red
        {"rgb": "#ff73de", "label": "500"}, # Pink
        {"rgb": "#8601a8", "label": ">500 "} # Purple
    ]
    
    # Define boundaries
    # should start at 0 then next value is the start of the color_label_pairs 
    # number of boundaries should be the number of color_label_pairs + 1
    # 5000 is just the declared upper limit but it can be adjusted if needed
    boundaries = [0, 0.1, 10, 25, 50, 100, 200, 500, 5000, 10000]

    # Extract RGB values and tick labels
    rgb = [entry["rgb"] for entry in color_label_pairs]
    tick_labels = [entry["label"] for entry in color_label_pairs]

    return rgb, boundaries, tick_labels


# function to get the date argument or compute default (yesterday)
def get_date_from_args():
    try:
        return sys.argv[1]
    except IndexError:
        return (datetime.now() - timedelta(days=1)).strftime("%Y%m%d")

# Pure function to fetch data from the API 
def fetch_rainfall_data(api_url):
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.json()
    return None

# Pure function to process the API data into a pandas DataFrame
def process_rainfall_data(data):
    data_list = []
    for station in data:
        total_value = station["total"]
        
        if station["total"] is not None and not station["total"].isdigit():
            total_value = station["total"]  # Use the original string value
        else:
            # Convert total to float and round it to one decimal place
            total_value = round(float(station["total"]), 1) if station["total"] is not None else 0
        
        data_list.append({
            "#": station["stn_number"],
            "Name": station["stn_name"],
            "lat": station["lat"],
            "lon": station["lon"],
            "RR": total_value
        })
    return pd.DataFrame(data_list)

# Pure function to handle the interpolation
def interpolate_data(df):
    lon = df['lon'].astype(float)
    lat = df['lat'].astype(float)
    obs_rr = df['RR'].astype(float)
    grid_lon, grid_lat = np.meshgrid(np.linspace(114, 127, 500), np.linspace(21, 5, 500), sparse=False)
    rbf = Rbf(lon, lat, obs_rr, function='linear')
    return grid_lon, grid_lat, rbf(grid_lon, grid_lat)

# Pure function for reading shapefile
def load_shapefile(filepath):
    return gpd.read_file(filepath)

# Pure function for performing spatial join
def mask_data_with_shapefile(interpolated_data, shapefile):
    interpolated_gdf = gpd.GeoDataFrame(
        interpolated_data,
        geometry=gpd.points_from_xy(interpolated_data.Longitude, interpolated_data.Latitude)
    )
    return gpd.sjoin(interpolated_gdf, shapefile, how='inner', op='intersects')

# Function to create the plot
def plot_isohyet(interpolated_data, philippines, folder, date, df, filename):
    rgb, boundaries, tick_labels = get_color_settings()

    cmap = ListedColormap(rgb)
    norm = matplotlib.colors.BoundaryNorm(boundaries, cmap.N, clip=True)

    # Create the figure and axis
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_axis_off()

    # Plot the shapefile boundary with adjusted extent
    philippines.boundary.plot(ax=ax, color='black', linewidth=1)

    # Set axis limits based on the shapefile's extent
    xlim = (philippines.total_bounds[0], philippines.total_bounds[2])  # (min_x, max_x)
    ylim = (philippines.total_bounds[1], philippines.total_bounds[3])  # (min_y, max_y)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    # Set aspect ratio to ensure the plot doesn't distort the shape
    ax.set_aspect('equal', 'box')

    # Plot the interpolated data
    interpolated_data.plot(column='Interpolated_Rainfall', cmap=cmap, norm=norm, ax=ax, markersize=5)
    
    # Legend outside the figure
    divider = make_axes_locatable(ax)
    cax = divider.append_axes("bottom", size="2%", pad=0)
    
    tick_positions = [0.5 * (boundaries[i] + boundaries[i + 1]) for i in range(len(boundaries) - 1)]
    
    # Create a ScalarMappable with the colormap and norm
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])

    # Add the color bar
    cbar = plt.colorbar(sm, cax=cax, orientation="horizontal", boundaries=boundaries, ticks=tick_positions)
    cbar.ax.set_xticklabels(tick_labels, fontsize=6)
    cbar.set_label('mm', size=10)
    cbar.ax.tick_params(size=0)

    # Add a small image (logo)
    small_image = mpimg.imread(f'{folder}/Resources/PAGASA_Logo.png')
    small_image_ax = fig.add_axes([0.13, 0.87, 0.1, 0.1])
    small_image_ax.imshow(small_image)
    small_image_ax.axis('off')

    # Add labels and text
    date_obj = datetime.strptime(date, "%Y%m%d")
    formatted_date = date_obj.strftime("%B %d, %Y")

    upper_left_text = f"24-HOUR ISOHYETAL ANALYSIS\n{formatted_date}"
    fig.text(0.24, 0.91, upper_left_text, fontsize=12, color='black', weight='bold')

    iso = "WFS-13 Rev.1/15-01-2024"
    fig.text(0.68, 0.97, iso, fontsize=10, color='black', weight='bold')

    synop = "24-HOUR HIGHEST RAINFALL(mm)"
    fig.text(0.14, 0.83, synop, fontsize=10, color='blue', weight='bold')

    selected_data1 = df.iloc[:5, [0]]  # Station numbers
    selected_data2 = df.iloc[:5, [1]]  # Station names
    selected_data3 = df.iloc[:5, [4]]  # Rainfall (RR) values

    selected_data2['Name'] = selected_data2['Name'].apply(lambda x: x[:25] + '...' if len(x) > 30 else x.ljust(30))

    desired_width = 30
    selected_data2['Name'] = selected_data2['Name'].str.ljust(desired_width)
    selected_data3['RR'] = selected_data3['RR'].astype(str)
    selected_data3['RR'] = selected_data3['RR'].str.ljust(desired_width)

    text_representation1 = selected_data1.to_string(header=False, index=False)
    text_representation2 = selected_data2.to_string(header=False, index=False)
    text_representation3 = selected_data3.to_string(header=False, index=False)

    fig.text(0.14, 0.76, text_representation1, fontsize=8, color='blue', weight='bold')
    fig.text(0.19, 0.76, text_representation2, fontsize=8, color='blue', weight='bold')
    fig.text(0.41, 0.76, text_representation3, fontsize=8, color='blue', weight='bold')

    rr_obsog = df['RR']
    outline_effect = [withStroke(linewidth=3, foreground='white')]
    for i, rr in enumerate(rr_obsog):
        ax.annotate(f'{rr:.1f}', (df['lon'][i], df['lat'][i]), fontsize=8, color='black',
                    alpha=0.7, path_effects=outline_effect)

    # Adjust the layout to ensure no cut-off and consistent dimensions
    fig.tight_layout()

    # Save the figure with adjusted dimensions and padding
    plt.savefig(f'{folder}/isohyet_images/{filename}', bbox_inches='tight', pad_inches=0.1, dpi=1200)

# Function to transfer data to NAS
def transfer_to_nas(source_path, date, folder):
    transfer = os.path.join(folder, '../copytotera')
    sys.path.append(transfer)
    from copytotera import mount_network_server, transfer_to_nas, nas_local_dir

    nas_remote_path = 'wd.s.dstor.pagasa.local/wfs/Isohyetal/'
    previous_day_date = datetime.now() - timedelta(days=1)
    previous_day_formatted = previous_day_date.strftime("%Y/%m %b'%y").upper()

    mount_network_server(nas_remote_path, nas_local_dir)
    transfer_to_nas(source_path, f'{nas_local_dir}/{previous_day_formatted}/')

# Main function to coordinate the workflow
def main():
    
    
    date = get_date_from_args()
    filename = f'{date}_v2.png'
    
    # Construct the API URL dynamically based on the date
    api_url = f'http://10.11.1.107/api/rainfall/{date}'
    # api_url = f'http://10.11.1.107/api/rainfall-adjusted/{date}0000'
    
    # api_url = f'http://10.11.1.107/api/rainfall-adjusted/{date}0000'
    
    data = fetch_rainfall_data(api_url)
    if data is None:
        print("Failed to fetch data.")
        return

    df = process_rainfall_data(data)
    folder = os.path.dirname(os.path.abspath(__file__))
    df.to_excel(f"{folder}/output.xlsx", index=False)

    rr_obs = pd.read_excel(f'{folder}/output.xlsx')
    rr_obs['RR'] = rr_obs['RR'].replace(['T', '-'], '0').astype(float)
    rr_obs_sorted = rr_obs.sort_values(by='RR', ascending=False).reset_index(drop=True)

    grid_lon, grid_lat, grid_rr = interpolate_data(rr_obs_sorted)
    interpolated_data = pd.DataFrame({'Longitude': grid_lon.flatten(), 'Latitude': grid_lat.flatten(),
                                      'Interpolated_Rainfall': grid_rr.flatten()})
    
    philippines = load_shapefile(f'{folder}/Resources/Provinces.shp')
    interpolated_data_masked = mask_data_with_shapefile(interpolated_data, philippines)

    plot_isohyet(interpolated_data_masked, philippines, folder, date, rr_obs_sorted, filename)
    transfer_to_nas(f'{folder}/isohyet_images/{filename}', date, folder)

if __name__ == "__main__":
    main()
