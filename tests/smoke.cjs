// Run from the package root with: node tests/smoke.cjs
// Requires Playwright and a Chromium installation.
const {chromium}=require('playwright');
const {strict:assert}=require('assert');
const {pathToFileURL}=require('url');
const path=require('path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:1280,height:900}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('dialog',d=>d.accept());
 const source=path.resolve(process.env.SITE_DIR||'site');
 async function go(slug=''){await page.goto(pathToFileURL(path.join(source,slug,'index.html')).href)}
 async function resultContains(s){assert((await page.locator('#result').innerText()).includes(s),s)}
 await go();assert.equal(await page.locator('.tile').count(),7);
 await page.screenshot({path:'/tmp/cozival-home.png',fullPage:true});
 await go('meal-planner');await page.getByRole('textbox',{name:'Monday Breakfast'}).fill('Oatmeal');await page.reload();assert.equal(await page.getByRole('textbox',{name:'Monday Breakfast'}).inputValue(),'Oatmeal');await page.click('#clear');assert.equal(await page.getByRole('textbox',{name:'Monday Breakfast'}).inputValue(),'');
 await go('grocery-list');await page.fill('#items','Apples, apples, spinach');await page.getByRole('button',{name:'Add to list'}).click();assert.equal(await page.locator('.check-row').count(),2);await page.locator('.check-row input').first().check();await page.reload();assert.equal(await page.locator('.check-row input:checked').count(),1);await page.click('#clear-checked');assert.equal(await page.locator('.check-row').count(),1);await page.click('#clear');assert.equal(await page.locator('.check-row').count(),0);
 await go('cups-to-grams');await page.fill('#cups','2');await page.getByRole('button',{name:'Convert'}).click();await resultContains('240 g');
 await go('recipe-scaler');await page.getByRole('button',{name:'Scale recipe'}).click();await resultContains('3 cups flour');await resultContains('0.75 tsp salt');await resultContains('2.25 cups milk');
 await go('measurement-converter');await page.selectOption('#to','3');await resultContains('8 US fl oz');await page.selectOption('#kind','temperature');await page.fill('#amount','350');await page.getByRole('button',{name:'Convert'}).click();await resultContains('176.66667 °C');await page.selectOption('#kind','weight');await page.selectOption('#from','1');await page.selectOption('#to','2');await page.fill('#amount','1');await page.getByRole('button',{name:'Convert'}).click();await resultContains('453.59237 g');
 await go('food-storage');await resultContains('1–2 days');await page.selectOption('#food','4');await resultContains('3–5 days');
 await go('cleaning-checklist');await page.locator('.check-row input').first().check();await page.reload();assert.equal(await page.locator('.check-row input:checked').count(),1);await page.click('#clear');assert.equal(await page.locator('.check-row input:checked').count(),0);
 await page.setViewportSize({width:390,height:844});for(const slug of ['', 'meal-planner','grocery-list','cups-to-grams','recipe-scaler','measurement-converter','food-storage','cleaning-checklist']){await go(slug);assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),slug+' horizontal overflow')}
 await go();await page.screenshot({path:'/tmp/cozival-mobile.png',fullPage:true});await go('measurement-converter');await page.screenshot({path:'/tmp/cozival-tool-mobile.png',fullPage:true});
 assert.deepEqual(errors,[]);await browser.close();console.log('PASS: seven tool workflows, persistence, clearing, mobile width and no JS errors');
})().catch(e=>{console.error(e);process.exit(1)});
