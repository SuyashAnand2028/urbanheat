from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from datetime import date
app=FastAPI(title='UrbanHeat API')
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:8083'],allow_methods=['GET'],allow_headers=['*'])
ZONES=[('Central',12.9716,77.5946,35.2),('East',12.978,77.70,37.4),('South',12.91,77.59,32.1),('North',13.05,77.59,34.5)]
def risk(t): return 'high' if t>=35 else 'moderate' if t>=32 else 'low'
@app.get('/zones')
def zones(min_temp:float=Query(0,ge=0,le=60)):
 return {'type':'FeatureCollection','features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[lon,lat]},'properties':{'name':name,'temperature':t,'risk':risk(t),'source':'synthetic'}} for name,lat,lon,t in ZONES if t>=min_temp]}
@app.get('/trends')
def trends():
 return [{'day':i+1,'temperature':round(sum(z[3] for z in ZONES)/len(ZONES)+(i-3)*.3,1)} for i in range(7)]
