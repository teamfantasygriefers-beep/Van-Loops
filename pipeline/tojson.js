const topo=require('us-atlas/states-10m.json');const {feature}=require('topojson-client');
const fc=feature(topo,topo.objects.states);
const want=['California','Nevada','Oregon','Washington','Idaho','Utah','Arizona','Montana','Wyoming','Colorado','New Mexico'];
const keep=fc.features.filter(f=>want.includes(f.properties.name));
require('fs').writeFileSync('states.json',JSON.stringify({type:'FeatureCollection',features:keep}));
console.log(keep.length);
