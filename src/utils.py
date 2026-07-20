import rasterio as rio
import numpy as np

prefire_R10m = "../data/raw/sentinel2_prefire/S2A_MSIL2A_20240727T094031_N0511_R036_T33TXH_20240727T154151.SAFE/GRANULE/L2A_T33TXH_A047509_20240727T094822/IMG_DATA/R10m/"
prefire_R20m = "../data/raw/sentinel2_prefire/S2A_MSIL2A_20240727T094031_N0511_R036_T33TXH_20240727T154151.SAFE/GRANULE/L2A_T33TXH_A047509_20240727T094822/IMG_DATA/R20m/"
postfire_R10m = "../data/raw/sentinel2_postfire/S2A_MSIL2A_20240809T095031_N0511_R079_T33TXH_20240809T133058.SAFE/GRANULE/L2A_T33TXH_A047695_20240809T095347/IMG_DATA/R10m/"
postfire_R20m = "../data/raw/sentinel2_postfire/S2A_MSIL2A_20240809T095031_N0511_R079_T33TXH_20240809T133058.SAFE/GRANULE/L2A_T33TXH_A047695_20240809T095347/IMG_DATA/R20m/"

effis_path = "../data/raw/effis_burned_area/tucepi_fire_235863.shp"

def calculate_ndvi(red_band, nir_band):

    return (nir_band - red_band) / (nir_band + red_band)
    
def calculate_nbr(nir_band, swir2_band):

    return (nir_band - swir2_band) / (nir_band + swir2_band)

def calculate_evi(red_band, nir_band, blue_band):

    return 2.5 * (nir_band - red_band) / (nir_band + 6 * red_band - 7.5 * blue_band + 1)

def calculate_ndmi(nir_band, swir1_band):

    return (nir_band - swir1_band) / (nir_band + swir1_band)

def save_band(array, output_path, reference_raster):
    profile = reference_raster.profile
    profile.update(driver='GTiff', dtype=rio.float32, count=1, nodata=np.nan)
    
    with rio.open(output_path, 'w', **profile) as dst:
        dst.write(array.astype(rio.float32), 1)