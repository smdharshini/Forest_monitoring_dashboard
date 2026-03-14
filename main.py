import geemap
import ee

ee.Initialize(project="forest-monitor-ai-489814")

Map = geemap.Map(center=[10.5, 76.5], zoom=6)

# NDVI layer code here
# Map.addLayer(ndvi, vis_params, "NDVI")

Map.to_html("frontend/map.html")

print("Map saved successfully")