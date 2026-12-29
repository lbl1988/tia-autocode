const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const read = path => fs.readFileSync('dist/'+path,'utf8');
const {generate,load}=require('./dist/generate.js');
const example=()=>({
  project_name:'温度 <A> & B',custom_properties:{block_name:'FB_Test'},control_mode:'AUTO',loop_time:.1,
  parameters:[{name:'sensor',data_type:'REAL',param_type:'INPUT',default_value:0}],
  alarms:[{alarm_name:'上限',condition:'sensor > 95'}]
});
test('project JSON is round-trippable and outputs escape markup',()=>{
  const files=generate(example());
  assert.deepEqual(generate(load(files.json)),files);
  assert.match(files.scl,/#Alarm_1 := #sensor > REAL#95.0;/);
  assert.match(files.xml,/&lt;A&gt; &amp; B/);
  assert.match(files.md,/上限/);
  assert.deepEqual(fs.readdirSync('dist').sort(),['app.js','generate.js','index.html','style.css']);
});
test('invalid inputs fail closed',()=>{
  for (const change of [
    x=>x.parameters.push({...x.parameters[0],name:'SENSOR'}),
    x=>x.alarms[0].condition='sensor > 5; ignored',
    x=>x.alarms[0].condition='missing > 95',
    x=>x.parameters[0].name='END_VAR',
    x=>x.project_name='name\nstatement',
    x=>x.loop_time=0,
    x=>x.parameters[0].default_value='1e100',
    x=>x.parameters[0].description='bad\nline'
  ]){const x=example();change(x);assert.throws(()=>generate(x));}
  assert.throws(()=>load(JSON.stringify({...example(),private_field:true})));
});
test('BOOL and integer variable types enforce their own ranges',()=>{
  const p=example();p.parameters[0].data_type='BOOL';
  p.parameters[0].default_value=false;
  p.alarms[0].condition='sensor = true';
  assert.match(generate(p).scl,/#sensor = TRUE/);
  p.parameters[0].data_type='INT';p.parameters[0].default_value=32768;
  p.alarms[0].condition='sensor >= 5';
  assert.throws(()=>generate(p));
  p.parameters[0].default_value=32767;
  assert.match(generate(p).scl,/INT#32767/);
});
