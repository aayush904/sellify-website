"""Cartezy docs: one page per function, built into docs/<slug>.html by build.py.

{{SHOT:name|alt text}} becomes a figure with a real, annotated app screenshot
(assets/img/docs/<name>.webp, made by _shots/annotate.py). The numbered list after
it explains the numbered callouts in the picture. "film" names a narrated video in
assets/video/docs/<film>.mp4 (made in cartezy-promo/docs-films); it is left out
until the file exists.
"""

DOCS = [
    {
        "slug": "getting-started", "nav": "Getting started", "film": "getting-started",
        "title": "Get started with Cartezy",
        "desc": "Install Cartezy, switch on the app embed, create your first offer and place the widget on your product page.",
        "lede": "Install, switch on the app embed, create an offer, then place the widget. About ten minutes from install to a live offer.",
        "sections": [
            ("install", "Install and open the app", """
<p>Install Cartezy from the <a href="{{INSTALL}}">Shopify App Store</a> and approve the permissions. You start on the Free plan. The app opens on its home screen inside Shopify admin.</p>
{{SHOT:home|Cartezy home screen with the last 30 days, the Create offer button and the live offers list}}
<ol class="doc-shot-steps">
<li><b>Last 30 days.</b> Revenue from offers, orders with an offer, offer views and adds to cart, with the change from the 30 days before.</li>
<li><b>Create offer</b> opens the offer gallery.</li>
<li><b>Live offers</b> lists your top live offers with their adds and revenue.</li>
</ol>"""),
            ("embed", "Switch on the app embed", """
<p>The app embed loads the cart features (free gifts, cart goals, cart upsells, the cart drawer) and the script the product-page widgets share. In Shopify admin go to <em>Online Store &rarr; Themes &rarr; Customize &rarr; App embeds</em>.</p>
{{SHOT:embed|Theme editor App embeds panel with the Cartezy embed switched on}}
<ol class="doc-shot-steps">
<li>Switch on <b>Cartezy</b>, then press <em>Save</em> at the top right.</li>
</ol>"""),
            ("first-offer", "Create your first offer", """
<p>Go to <em>Offers &rarr; Create offer</em>. Each card in the gallery shows the widget shoppers will see; you can change every word and colour on the next screen.</p>
{{SHOT:gallery|Create an offer gallery with nine offer types}}
<ol class="doc-shot-steps">
<li>Filter by where the offer shows: product page, cart or checkout.</li>
<li>Click a card to open its editor. Quantity breaks is the best first offer for most stores.</li>
</ol>"""),
            ("place", "Place the widget", """
<p>Product-page offers (quantity breaks, bundles, frequently bought together, mix and match) need their block on the product template. In the theme editor open a product template, click <em>Add block</em>, pick the Cartezy block under <em>Apps</em>, move it under the price or the buy buttons and save. Cart offers need only the app embed.</p>
{{SHOT:store-qb|Quantity breaks widget on a live product page under the Buy it now button}}
<ol class="doc-shot-steps">
<li>The widget on the product page, in your theme's font.</li>
</ol>
<div class="note"><b>Works with your theme</b>Cartezy supports Online Store 2.0 themes, including Dawn, Horizon and most paid themes. Vintage themes can use the cart offers through the app embed.</div>"""),
        ],
    },
    {
        "slug": "quantity-breaks", "nav": "Quantity breaks", "film": "quantity-breaks",
        "title": "Quantity breaks: buy more, save more",
        "desc": "Set up quantity break tiers in Cartezy: quantities, labels, badges, a discount per tier and the widget design.",
        "lede": "Radio cards above Add to cart: buy 1, buy 2 and save 10%, buy 3 and save 15%. The price per item drops at each tier.",
        "sections": [
            ("tiers", "Set the tiers", """
<p>Create offer &rarr; <em>Quantity breaks</em>. Name the offer, write the headline shoppers see, and choose which products it shows on. Then set the tiers.</p>
{{SHOT:qb-tiers|Quantity breaks editor showing three tiers and the live preview}}
<ol class="doc-shot-steps">
<li>For each tier: the quantity, the label (for example "Duo") and an optional badge such as "Most popular".</li>
<li>The discount per tier: percent off, amount off, or a fixed price.</li>
<li>The preview updates as you type. Switch between Desktop and Phone above it.</li>
</ol>
<p>The discount is applied at checkout by a Shopify Function, from how many of that product are in the cart. It stays right if the shopper changes the quantity in the cart, and it works across all variants of the product.</p>"""),
            ("design", "Pick the design", """
{{SHOT:qb-design|Design section with five templates, layout options and collapsible style groups}}
<ol class="doc-shot-steps">
<li>Templates: Classic, Minimal, Bold, Soft and Dark. Picking one resets colours, shape and type; your text, layout and toggles stay.</li>
<li>Layout: vertical, horizontal or grid, with spacing and padding sliders.</li>
<li>Colours, shape, headline and text, prices and savings, and custom CSS for developers.</li>
</ol>
<p>Press <em>Go live</em> when the preview looks right, then add the <em>Cartezy quantity breaks</em> block to your product template.</p>"""),
        ],
    },
    {
        "slug": "product-bundles", "nav": "Product bundles", "film": "product-bundles",
        "title": "Product bundles: sell a set together",
        "desc": "Create a fixed product bundle in Cartezy with a bundle discount, choose where it shows and how it stacks with other discounts.",
        "lede": "A fixed set of products sold together at a lower price, added to the cart in one click.",
        "sections": [
            ("set-up", "Build the bundle", """
<p>Create offer &rarr; <em>Product bundle</em>.</p>
{{SHOT:bundle|Product bundle editor with basics, products, discount and live preview}}
<ol class="doc-shot-steps">
<li>The offer name (only you see it), the headline shoppers see, and the discount name shown at checkout.</li>
<li><b>Choose products</b> for the bundle. Shoppers pick sizes and colours on the page, and the exact variant they pick goes in the cart.</li>
<li>The discount: percent off, amount off or a fixed bundle price. It is worked out at checkout from current prices, so it stays right when you change a product's price.</li>
<li>The live preview shows the total and the saving.</li>
</ol>
<p>Only complete sets get the discount. Every bundled line shows "Bundle: <em>your headline</em>" on the order and packing slip, so packers know what goes together.</p>"""),
            ("where", "Where it shows and stacking", """
{{SHOT:stacking|Where it shows and Discount stacking sections of the bundle editor}}
<ol class="doc-shot-steps">
<li>Show the widget on specific products, or on all of them.</li>
<li>Choose which other discounts can apply on top. Leave order discounts on so customers' promo codes keep working.</li>
</ol>"""),
        ],
    },
    {
        "slug": "frequently-bought-together", "nav": "Frequently bought together", "film": "frequently-bought-together",
        "title": "Frequently bought together",
        "desc": "Show a checklist of matching products on the product page with a discount when all are added, in Cartezy.",
        "lede": "A checklist of matching products under the one being viewed, with a discount when they are all added.",
        "sections": [
            ("set-up", "Set it up", """
<p>Create offer &rarr; <em>Frequently bought together</em>. The product being viewed comes first; you add the companions.</p>
{{SHOT:fbt|Frequently bought together editor and its preview with three ticked products}}
<ol class="doc-shot-steps">
<li><b>Choose products</b> to show with the one being viewed.</li>
<li>The discount that applies when every item is in the cart.</li>
<li>Shoppers can untick items before adding; the total updates. Out-of-stock items are hidden.</li>
</ol>
<p>Add the <em>Cartezy frequently bought together</em> block to the product template and save.</p>"""),
        ],
    },
    {
        "slug": "mix-and-match", "nav": "Mix and match", "film": "mix-and-match",
        "title": "Mix and match: build-your-own boxes",
        "desc": "Let shoppers pick any N items from a collection and save, with Cartezy mix and match tiers.",
        "lede": "Shoppers pick any mix from a collection. Pick 3 and get 10% off, pick 5 and get 20% off.",
        "sections": [
            ("set-up", "Set it up", """
<p>Create offer &rarr; <em>Mix and match</em>.</p>
{{SHOT:mixmatch|Mix and match editor with collection picker, tiers and the preview with a progress bar}}
<ol class="doc-shot-steps">
<li>Choose the collection shoppers pick from.</li>
<li>Add tiers: how many items, the label, an optional badge, and the discount.</li>
<li>Shoppers see how close they are to the deal as they add items.</li>
</ol>
<p>The discount applies once the cart holds that many items from the collection, in any mix. Add the <em>Cartezy mix &amp; match</em> block to a product template.</p>"""),
        ],
    },
    {
        "slug": "buy-x-get-y", "nav": "Buy X, get Y", "film": "buy-x-get-y",
        "title": "Buy X, get Y",
        "desc": "Run buy one get one free, or buy two get one half price, with Cartezy. The cheapest qualifying items are discounted.",
        "lede": "Buy one, get one free. Or buy two, get one half price. The deal shows on the product page and applies in the cart.",
        "sections": [
            ("set-up", "Set it up", """
<p>Create offer &rarr; <em>Buy X, get Y</em>.</p>
{{SHOT:bxgy|Buy X get Y editor with product scope, the buy and get quantities and the repeat option}}
<ol class="doc-shot-steps">
<li>Which products count: all products, or specific products or collections.</li>
<li>How many they buy, how many they get, and the percent off those (100 makes them free).</li>
<li>Repeat the deal (buy 2 get 2, buy 3 get 3), and whether the free items are different products.</li>
</ol>
<p>The cheapest qualifying items are the ones discounted.</p>"""),
        ],
    },
    {
        "slug": "free-gift", "nav": "Free gift", "film": "free-gift",
        "title": "Free gift with purchase",
        "desc": "Add a free gift to the cart automatically when it reaches a set amount, with a progress bar, in Cartezy.",
        "lede": "A gift is added to the cart when it reaches a set amount, and removed if the cart drops below it.",
        "sections": [
            ("set-up", "Set it up", """
<p>Create offer &rarr; <em>Free gift</em>. The app embed must be on: it adds and removes the gift as the cart changes.</p>
{{SHOT:freegift|Free gift editor with gift picker, unlock amount and cart preview with a progress bar}}
<ol class="doc-shot-steps">
<li><b>Choose gift</b>: the product variant to give.</li>
<li>The cart amount that unlocks it.</li>
<li>Shoppers see how far they are from the gift in the cart.</li>
</ol>
<p>The gift is a real order line at 100% off, marked "Free gift", so it prints on the packing slip and ships with the order.</p>
<div class="note mint"><b>Tip</b>Keep the gift in stock and turn off "Continue selling when out of stock" on it, so it is never promised when you can't ship it.</div>"""),
        ],
    },
    {
        "slug": "cart-goals", "nav": "Cart goals", "film": "cart-goals",
        "title": "Cart goals: rewards for bigger carts",
        "desc": "Show a progress bar in the cart with rewards at set amounts: free shipping, a percent off the order, or a gift.",
        "lede": "A progress bar in the cart drawer and cart page. Each step unlocks a reward: free shipping, a percent off, or a gift.",
        "sections": [
            ("set-up", "Set the goals", """
<p>Create offer &rarr; <em>Cart goals</em>.</p>
{{SHOT:cartgoals|Cart goals editor with two goals and the live progress bar}}
<ol class="doc-shot-steps">
<li>The first goal: the cart amount, the reward and its label.</li>
<li>A second goal, for example 10% off the order at a higher amount.</li>
<li><b>Add goal</b> for more steps.</li>
<li>The preview shows the bar as shoppers will see it.</li>
</ol>"""),
            ("store", "In the cart", """
{{SHOT:store-cart|Cart page with the cart goals bar, a discounted line and cart upsell suggestions}}
<ol class="doc-shot-steps">
<li>The goals bar at the top of the cart.</li>
<li>Offer discounts show on the line itself.</li>
<li>Cart upsells sit under the items (see <a href="/docs/upsells">Upsells</a>).</li>
</ol>
<p>The wording comes from the app embed: "You're [amount] away from [reward]". Change it under <em>App embeds &rarr; Cartezy</em>.</p>"""),
        ],
    },
    {
        "slug": "upsells", "nav": "Cart and checkout upsells", "film": "upsells",
        "title": "Cart and checkout upsells",
        "desc": "Suggest add-ons in the cart, in a popup after add to cart, and inside checkout or on the thank-you page, with Cartezy.",
        "lede": "Suggested add-ons in the cart and in a popup after add to cart, plus one-click offers in checkout.",
        "sections": [
            ("cart", "Cart upsell", """
<p>Create offer &rarr; <em>Cart upsell</em>.</p>
{{SHOT:cartupsell|Cart upsell editor with product picker, popup option and discount}}
<ol class="doc-shot-steps">
<li><b>Choose products</b> to suggest, and how many to show at most.</li>
<li>Optionally show them in a popup right after add to cart. It shows at most three times per visit and never on the cart page.</li>
<li>An optional discount on the suggested items. Leave it at 0 for a plain suggestion.</li>
</ol>
<p>Products already in the cart are skipped.</p>"""),
            ("checkout", "Checkout upsell", """
<p>Create offer &rarr; <em>Checkout upsell</em> (Growth plan).</p>
{{SHOT:checkout|Checkout upsell editor with products, discount and the note about adding the checkout block}}
<ol class="doc-shot-steps">
<li>The products to suggest.</li>
<li>The discount on them.</li>
<li>After going live, add the <em>Cartezy upsell</em> block in <em>Settings &rarr; Checkout &rarr; Customize</em>. On stores not on Shopify Plus it shows on the thank-you page.</li>
</ol>"""),
        ],
    },
    {
        "slug": "cart-drawer", "nav": "Cart drawer", "film": "cart-drawer",
        "title": "The Cartezy cart drawer",
        "desc": "Turn on the Cartezy cart drawer and set its announcement bar, trust badges, delivery estimate and add-ons.",
        "lede": "An optional slide-out cart with an announcement bar, trust badges, a delivery estimate and one-tap add-ons.",
        "sections": [
            ("settings", "Drawer settings", """
<p>Switch it on in the theme editor under <em>App embeds &rarr; Cartezy &rarr; Use the Cartezy cart drawer</em>. Then set it up in the app under <em>Cart drawer</em>. Cart goals, free gifts and cart upsells come from your offers.</p>
{{SHOT:drawer|Cart drawer settings with announcement bar, trust badges, add-ons and a live drawer preview}}
<ol class="doc-shot-steps">
<li>Announcement bar: messages at the top of the drawer, one per line, with colours and how long each shows.</li>
<li>Trust badges and payment icons, and a delivery estimate.</li>
<li>Add-ons such as shipping protection or gift wrap. Each adds a product from your store, so it is priced, taxed and fulfilled like any other item. Shoppers tick them; they are never pre-ticked.</li>
<li>The preview updates as you change settings.</li>
</ol>"""),
        ],
    },
    {
        "slug": "ab-tests", "nav": "Offer A/B tests", "film": "ab-tests",
        "title": "Offer A/B tests",
        "desc": "Show a second version of a Cartezy offer to part of your visitors and see which gets more add-to-carts.",
        "lede": "Show a second version of an offer to part of your visitors and keep the one that gets more add-to-carts.",
        "sections": [
            ("set-up", "Set up version B", """
<p>Open a live offer. Offer A/B tests work on quantity breaks, bundles, frequently bought together, mix and match and cart upsells.</p>
{{SHOT:ab-off|A/B test section with the Set up version B button}}
<ol class="doc-shot-steps">
<li>Click <b>Set up version B</b>.</li>
</ol>
{{SHOT:ab-setup|Version B settings: share of visitors, headline and pricing}}
<ol class="doc-shot-steps">
<li>The share of visitors who see B.</li>
<li>Version B's headline.</li>
<li>Version B's pricing for each tier.</li>
</ol>
<p>Save the offer to start the test. Each visitor always sees the same version, and its discount follows them to checkout. Results appear in the same section as visitors see each version; end the test by keeping A or B.</p>"""),
        ],
    },
    {
        "slug": "analytics", "nav": "Analytics", "film": "analytics",
        "title": "Offer analytics",
        "desc": "See revenue from offers, orders with an offer, views and adds to cart, by day and by offer, in Cartezy.",
        "lede": "Revenue, orders, views and adds for every offer, compared with the period before.",
        "sections": [
            ("overview", "The analytics page", """
{{SHOT:analytics|Analytics page with date range, four totals, a daily chart and a table by offer}}
<ol class="doc-shot-steps">
<li>Pick 7, 30 or 90 days.</li>
<li>Revenue from offers, orders with an offer, offer views and adds to cart, with the change from the period before. Click a total to chart it by day.</li>
<li>Each offer's views, adds, add rate, orders, revenue and discount given. Sort by top revenue, most adds or best add rate.</li>
</ol>
<p>Revenue counts order lines added through a Cartezy offer, after discounts.</p>"""),
            ("offers", "Manage offers", """
{{SHOT:offers-list|Offers list with filters and the pause and duplicate buttons}}
<ol class="doc-shot-steps">
<li>Filter by live, paused or draft, or search by name.</li>
<li>Pause an offer or duplicate it from the list.</li>
</ol>"""),
        ],
    },
    {
        "slug": "troubleshooting", "nav": "Discounts, orders and fixes", "film": None,
        "title": "Discounts, orders and troubleshooting",
        "desc": "How Cartezy discounts stack with promo codes, how bundles appear on orders, and what to check when a widget or discount doesn't show.",
        "lede": "How discounts stack, what orders look like, and what to check when something doesn't show.",
        "sections": [
            ("discounts", "Discounts and stacking", """
<p>Each live offer is an automatic discount in Shopify, named after the offer's discount name at checkout. You'll see them under <em>Discounts</em> in Shopify admin. Change them in Cartezy, not there.</p>
<p>By default every Cartezy discount combines with order and shipping discounts, so customers' promo codes keep working. Change this per offer under <em>Discount stacking</em>. If two offers cover the same product, the lower priority number shows first. Cartezy never discounts the same item twice.</p>"""),
            ("orders", "Orders and fulfilment", """
<ul>
<li>Bundle, bought-together and mix and match lines carry a visible <code>Bundle</code> property with the offer's headline. It prints on packing slips and is sent to fulfilment apps.</li>
<li>Gift lines are marked "Free gift".</li>
</ul>"""),
            ("fixes", "Troubleshooting", """
<h3>The widget doesn't show</h3>
<p>Check that the offer is live, that it covers this product, that its block is on the product template the product uses, and that the app embed is on.</p>
<h3>The discount doesn't apply at checkout</h3>
<p>Check that the cart holds a complete set (bundles) or enough items (tiers). If a promo code removes the offer discount, check the offer's stacking settings and the code's own combination settings in Shopify.</p>
<h3>The cart doesn't update after adding</h3>
<p>In the theme editor open <em>App embeds &rarr; Cartezy</em> and turn on <em>Refresh the cart drawer after Cartezy changes</em>, or email us your theme name.</p>
<p>Still stuck? Email <a href="mailto:aayushat902@gmail.com">aayushat902@gmail.com</a> with your shop domain and a link to the product.</p>"""),
        ],
    },
]
