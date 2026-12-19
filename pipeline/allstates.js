const topo=require('us-atlas/states-10m.json');const {feature}=require('topojson-client');
const fc=feature(topo,topo.objects.states);
const w=require('world-atlas/countries-50m.json');const wc=feature(w,w.objects.countries);
const ca=wc.features.filter(f=>f.properties.name==='Canada'||f.properties.name==='Mexico');
const keep=fc.features.filter(f=>!['Hawaii','Puerto Rico','American Samoa','Guam','Commonwealth of the Northern Mariana Islands','United States Virgin Islands'].includes(f.properties.name));
require('fs').writeFileSync('states_all.json',JSON.stringify({type:'FeatureCollection',features:keep.concat(ca)}));
console.log(keep.length, ca.length);
