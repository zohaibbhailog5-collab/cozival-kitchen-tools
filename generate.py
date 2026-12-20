from pathlib import Path
from html import escape
import json
root=Path(__file__).parent/'site'
tools=[
("meal-planner","Weekly Meal Planner","Plan breakfast, lunch and dinner for every day of the week.","calendar","Planning"),
("grocery-list","Grocery List Generator","Turn your shopping items into an organized, reusable checklist.","basket","Planning"),
("cups-to-grams","Cups to Grams Converter","Convert US cups to approximate grams for common ingredients.","scale","Cooking"),
("recipe-scaler","Recipe Serving Calculator","Scale your recipe ingredients for a different number of servings.","recipe","Cooking"),
("measurement-converter","Kitchen Measurement Converter","Convert US volume, weight and oven temperature measurements.","ruler","Cooking"),
("food-storage","Food Storage Guide","Look up refrigerator and freezer storage guidance for common foods.","snow","Kitchen care"),
("cleaning-checklist","Kitchen Cleaning Checklist","Build a daily, weekly and monthly kitchen cleaning routine.","sparkle","Kitchen care")]
icons={
"calendar":"<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M16 3v4M8 3v4M3 10h18M8 14h2m4 0h2m-8 3h2'/>",
"basket":"<path d='m4 10 3 10h10l3-10H4Zm-2 0h20M8 10l4-7 4 7m-7 3v4m6-4v4'/>",
"scale":"<rect x='4' y='4' width='16' height='16' rx='3'/><path d='M8 10a4 4 0 0 1 8 0m-4 0 2-3M8 16h8'/>",
"recipe":"<rect x='5' y='3' width='14' height='18' rx='2'/><path d='M9 7h6M9 11h6M9 15h4'/>",
"ruler":"<path d='m3 16 13-13 5 5L8 21 3 16Zm5-5 3 3m1-7 3 3m1-7 3 3'/>",
"snow":"<path d='M12 2v20M3 7l18 10M3 17 21 7M9 4l3 3 3-3m-6 16 3-3 3 3M3 11l4-1-1-4m12 12 1-4 3-1M3 13l4 1-1 4m12-12 1 4 3 1'/>",
"sparkle":"<path d='m12 2 2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2Z'/>"}
def icon(i):return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">'+icons[i]+'</svg>'
def page(title,desc,path,body,kind="",prefix="../"):
    urlpath=path
    titlefull=title+' | Cozival Kitchen Tools' if path else 'Free Kitchen Tools & Calculators | Cozival'
    canonical='<!-- canonical-insert -->'
    schema={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"inLanguage":"en-US"}
    return f'''<!doctype html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(titlefull)}</title><meta name="description" content="{escape(desc,quote=True)}"><meta name="robots" content="index, follow">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(titlefull,quote=True)}"><meta property="og:description" content="{escape(desc,quote=True)}"><meta property="og:site_name" content="Cozival Kitchen Tools"><meta name="twitter:card" content="summary">
{canonical}
<script type="application/ld+json">{json.dumps(schema)}</script>
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/style.css"><script defer src="{prefix}assets/app.js"></script></head>
<body data-tool="{kind}"><a class="skip" href="#main">Skip to content</a>
<header><div class="nav"><a class="brand" href="{prefix}index.html"><span class="brandmark">C</span><span>cozival<span class="brand-sub">KITCHEN TOOLS</span></span></a><nav aria-label="Main navigation"><a href="{prefix}index.html#tools">All tools</a><a href="https://cozival.com/">Cozival guides <span aria-hidden="true">↗</span></a></nav></div></header>
<main id="main">{body}</main>
<footer><div><a class="brand" href="{prefix}index.html"><span class="brandmark">C</span><span>cozival</span></a><p>Free, practical tools for your everyday kitchen.</p><a href="https://cozival.com/">Explore home &amp; kitchen guides at Cozival ↗</a></div><div><strong>Privacy</strong><p>Tools run locally in your browser. No account required. Saved plans and lists stay in this browser; use Clear to remove them. GitHub's hosting logs may apply.</p></div></footer></body></html>'''
def tile(t,prefix=""):
    slug,title,desc,ico,cat=t
    return f'<a class="tile" href="{prefix}{slug}/index.html"><span class="tile-icon">{icon(ico)}</span><h3>{title}</h3><p>{desc}</p><span class="tile-action">Open tool <span aria-hidden="true">→</span></span></a>'
home='<section class="hero"><div class="hero-inner"><div><p class="eyebrow">MAKE EVERYDAY COOKING EASIER</p><h1>A little more order.<br><em>A lot less guesswork.</em></h1><p class="lead">Seven free, practical kitchen tools for planning meals, shopping smarter, measuring ingredients and keeping your kitchen organized.</p><a class="primary button" href="#tools">Explore the tools <span aria-hidden="true">↓</span></a></div><div class="hero-panel"><div class="mini-head"><span>YOUR KITCHEN, SIMPLIFIED</span><span class="dot"></span></div><div class="mini-row"><span class="tile-icon">'+icon("calendar")+'</span><div><b>Plan the week</b><small>Meals and shopping lists</small></div></div><div class="mini-row"><span class="tile-icon">'+icon("scale")+'</span><div><b>Measure with confidence</b><small>US kitchen conversions</small></div></div><div class="mini-row"><span class="tile-icon">'+icon("sparkle")+'</span><div><b>Keep it fresh</b><small>Storage and cleaning routines</small></div></div></div></div></section><section class="wrap tools" id="tools"><div class="section-head"><h2>Find the right tool</h2><p>Free to use, with no sign-up or downloads.</p></div>'
for category in ["Planning","Cooking","Kitchen care"]:
    home+=f'<h3 class="category">{category}</h3><div class="tiles">'+"".join(tile(t) for t in tools if t[4]==category)+'</div>'
home+='</section><section class="wrap callout"><div><h2>Make more of your kitchen</h2><p>Find appliance buying guides, kitchen organization ideas and practical home advice on Cozival.</p></div><a class="button secondary" href="https://cozival.com/">Visit Cozival ↗</a></section>'
(root/'index.html').write_text(page("Free Kitchen Tools & Calculators","Seven free US kitchen tools: meal planner, grocery list, cups to grams, recipe scaler, measurement converter, food storage guide and cleaning checklist.","",home,prefix=""))
contents={
"meal-planner":'''<div class="toolbar"><button class="secondary" id="print">Print plan</button><button class="secondary" id="clear">Clear plan</button></div><div class="scroll"><table class="planner"><thead><tr><th scope="col">Day</th><th scope="col">Breakfast</th><th scope="col">Lunch</th><th scope="col">Dinner</th></tr></thead><tbody id="days"></tbody></table></div><p class="status" id="status" aria-live="polite"></p>''',
"grocery-list":'''<form id="grocery-form"><label for="items">Shopping items (one per line or comma-separated)</label><textarea id="items" rows="5" placeholder="Milk, eggs, spinach&#10;2 cans tomatoes"></textarea><label for="category">Category</label><select id="category"><option>Produce</option><option>Dairy &amp; eggs</option><option>Meat &amp; seafood</option><option>Pantry</option><option>Frozen</option><option>Household</option><option>Other</option></select><button class="primary" type="submit">Add to list</button></form><div class="toolbar"><button class="secondary" id="print">Print list</button><button class="secondary" id="clear-checked">Remove checked</button><button class="secondary" id="clear">Clear list</button></div><p id="status" class="status" aria-live="polite"></p><div id="grocery-output"></div>''',
"cups-to-grams":'''<form id="grams-form" class="form-grid"><div><label for="cups">US cups</label><input id="cups" type="number" min="0" step="any" value="1" required></div><div><label for="ingredient">Ingredient</label><select id="ingredient"><option value="120">All-purpose flour (spooned and leveled)</option><option value="200">Granulated sugar</option><option value="220">Packed brown sugar</option><option value="227">Butter</option><option value="237">Water</option><option value="245">Milk</option><option value="85">Rolled oats</option></select></div><button class="primary" type="submit">Convert</button></form><div id="result" class="result" role="status"></div><p class="note">This is an estimate, not an exact weight. Ingredient density varies by brand, humidity and packing. For baking, use your recipe's weights and a kitchen scale whenever possible.</p>''',
"recipe-scaler":'''<form id="recipe-form"><div class="form-grid"><div><label for="old-servings">Original servings</label><input id="old-servings" type="number" min="1" step="1" value="4" required></div><div><label for="new-servings">Desired servings</label><input id="new-servings" type="number" min="1" step="1" value="6" required></div></div><label for="recipe">Ingredients (one per line; quantity first)</label><textarea id="recipe" rows="6" required placeholder="2 cups flour&#10;1/2 tsp salt&#10;1 1/2 cups milk">2 cups flour
1/2 tsp salt
1 1/2 cups milk</textarea><p class="note">Use numbers, decimals, simple fractions or mixed fractions. Lines without a starting quantity will remain unchanged.</p><button type="submit" class="primary">Scale recipe</button></form><div class="result" id="result" role="status"></div><p class="note">Adjust seasoning, pan sizes and cooking times separately; they do not always scale linearly.</p>''',
"measurement-converter":'''<form id="measure-form"><label for="kind">Measurement type</label><select id="kind"><option value="volume">Volume</option><option value="weight">Weight</option><option value="temperature">Oven temperature</option></select><div class="form-grid"><div><label for="amount">Amount</label><input id="amount" type="number" step="any" value="1" required></div><div><label for="from">From</label><select id="from"></select></div><div><label for="to">To</label><select id="to"></select></div></div><button type="submit" class="primary">Convert</button></form><div class="result" id="result" role="status"></div><p class="note">US customary measures are used: 1 cup = 8 US fluid ounces = approximately 236.59 mL. Volume and weight are separate; ingredient density is needed to convert between them.</p>''',
"food-storage":'''<label for="food">Select food</label><select id="food"></select><div class="result storage-result" id="result" role="status"></div><p class="note">Assumes properly handled food in a refrigerator at 40°F (4°C) or colder and a freezer at 0°F (-18°C) or colder. Freezer times indicate quality, not a safety deadline. Do not use the chart to judge food that was mishandled or left out. Follow package instructions and official guidance.</p><p>Source: <a href="https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts">FoodSafety.gov cold food storage chart ↗</a>.</p>''',
"cleaning-checklist":'''<div class="toolbar"><button class="secondary" id="print">Print checklist</button><button class="secondary" id="clear">Reset progress</button></div><p class="status" id="status" aria-live="polite"></p><div class="progress" aria-hidden="true"><span id="progress"></span></div><div id="cleaning"></div>'''
}
tips={
"meal-planner":"Enter meals in each cell. Your entries are automatically saved in this browser when available. Print the plan or clear it before starting a new week.",
"grocery-list":"Enter groceries, choose a category and add them. Check off items as you shop. Duplicate names in the same category are skipped; quantities can be written in the item name.",
"cups-to-grams":"Choose your ingredient and enter the number of US cups. The converter multiplies by a typical grams-per-cup estimate.",
"recipe-scaler":"Enter the recipe's original and desired servings, then paste your ingredients. Quantities are multiplied by the ratio of new to original servings.",
"measurement-converter":"Choose a measurement type, enter a number, then select the starting and target units. Fluid ounces are volume; ounces are weight.",
"food-storage":"Select a food to compare recommended refrigeration time and freezer quality guidance from a US government reference.",
"cleaning-checklist":"Check off routine chores throughout the week. Progress is saved locally when available. Reset any time to start a fresh routine."}
for t in tools:
    slug,title,desc,ico,cat=t
    body=f'<div class="wrap tool-page"><a class="back" href="../index.html#tools">← All kitchen tools</a><div class="tool-heading"><span class="tile-icon">{icon(ico)}</span><div><p class="eyebrow">{cat.upper()}</p><h1>{title}</h1><p class="lead">{desc}</p></div></div><div class="tool-layout"><section class="workbench" aria-label="{title}">{contents[slug]}</section><aside><h2>How to use</h2><p>{tips[slug]}</p><hr><h2>More kitchen inspiration</h2><p>Explore our everyday home and kitchen guides.</p><a href="https://cozival.com/">Read Cozival guides ↗</a></aside></div><h2 class="related-title">More tools</h2><div class="tiles">'+''.join(tile(x,'../') for x in tools if x[0]!=slug)+'</div></div>'
    folder=root/slug;folder.mkdir(exist_ok=True);(folder/'index.html').write_text(page(title,desc,slug,body,slug))
