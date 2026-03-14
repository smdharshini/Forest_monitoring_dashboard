import ee
import geemap
import streamlit as st

# Initialize Earth Engine
ee.Initialize(project='forest-monitor-ai-489814')

st.title("🌳 AI Forest Monitoring System")
st.write("Western Ghats Deforestation Monitoring Dashboard")

# Western Ghats region
western_ghats = ee.Geometry.Rectangle([72.0, 8.0, 78.5, 21.0])

# 2018 data
collection_2018 = (
    ee.ImageCollection("COPERNICUS/S2_HARMONIZED")
    .filterBounds(western_ghats)
    .filterDate("2018-01-01", "2018-12-31")
)

image_2018 = collection_2018.median()
ndvi_2018 = image_2018.normalizedDifference(['B8', 'B4'])

# 2024 data
collection_2024 = (
    ee.ImageCollection("COPERNICUS/S2_HARMONIZED")
    .filterBounds(western_ghats)
    .filterDate("2024-01-01", "2024-12-31")
)

image_2024 = collection_2024.median()
ndvi_2024 = image_2024.normalizedDifference(['B8', 'B4'])

# Forest detection
forest_2018 = ndvi_2018.gt(0.45)
forest_2024 = ndvi_2024.gt(0.45)

# Forest loss
forest_loss = forest_2018.And(forest_2024.Not())

# Map
Map = geemap.Map(center=[13, 75], zoom=6)

Map.addLayer(ndvi_2024,
             {'min':0,'max':1,
              'palette':['brown','yellow','lightgreen','darkgreen']},
             'NDVI 2024')

Map.addLayer(forest_loss,
             {'palette':['red']},
             'Forest Loss')

Map.to_streamlit(height=600)