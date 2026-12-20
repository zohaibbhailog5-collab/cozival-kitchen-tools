const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync('site/assets/app.js','utf8');
const context=vm.createContext({document:{body:{dataset:{tool:''}}},console});
vm.runInContext(source,context);
function run(str){return vm.runInContext(str,context)}
assert.equal(run('convert("volume",1,0,3)'),8);
assert.equal(run('convert("volume",1,0,2)'),16);
assert.equal(run('convert("weight",1,1,2)'),453.59237);
assert.equal(run('convert("temperature",212,0,1)'),100);
assert.equal(run('convert("temperature",0,1,0)'),32);
assert.equal(run('parseQuantity("1 1/2 cups milk").q'),1.5);
assert.equal(run('parseQuantity("1/2 tsp salt").q'),0.5);
assert.equal(run('parseQuantity(".25 cups flour").q'),0.25);
assert.equal(run('parseQuantity("1/0 cups flour")'),null);
assert.equal(run('parseQuantity("Salt to taste")'),null);
assert.equal(run('fmt(1.5 * 6/4)'), '2.25');
console.log('PASS: US conversion and recipe parsing calculations');
