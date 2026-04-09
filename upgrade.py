import os

b = "C:/Users/ivan2/.openclaw/workspace/vokra-studio"

# Upgraded CSS with more visual punch
with open(b + "/src/styles/global.css", "w") as f:
    f.write(""":root{
  --accent:#e63946;
  --accent-glow:rgba(230,57,70,0.3);
  --bg:#0d1117;
  --bg2:#161b22;
  --bg3:#1c2128;
  --text:#f0f6fc;
  --muted:#8b949e;
  --border:#30363d;
  --max:900px;
  --gradient:linear-gradient(135deg,#e63946,#ff6b6b);
}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
a{color:var(--accent);text-decoration:none;transition:color 0.2s}
a:hover{color:#ff6b6b}
.container{max-width:var(--max);margin:0 auto;padding:0 1.5rem}
h1,h2,h3{line-height:1.3;margin-bottom:1rem}
h1{font-size:2.4rem;font-weight:800}
h2{font-size:1.7rem;margin-top:2.5rem;font-weight:700}
h3{font-size:1.3rem;margin-top:1.5rem}
p{margin-bottom:1rem;color:var(--muted);font-size:1.05rem}
img{max-width:100%;border-radius:12px}
ul,ol{margin-bottom:1rem;padding-left:1.5rem;color:var(--muted)}
li{margin-bottom:0.5rem}
strong{color:var(--text)}

/* Hero */
.hero{text-align:center;padding:0;position:relative;overflow:hidden;border-radius:0 0 16px 16px;margin-bottom:2rem}
.hero-img{width:100%;height:400px;object-fit:cover;display:block;filter:brightness(0.4)}
.hero-content{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);z-index:2;width:90%}
.hero h1{font-size:3.5rem;margin-bottom:0.3rem;letter-spacing:3px;text-shadow:0 2px 20px rgba(0,0,0,0.5)}
.hero .tagline{font-size:1.4rem;color:#fff;opacity:0.9;margin-bottom:1rem}
.hero .subtitle{font-size:1rem;color:rgba(255,255,255,0.7);max-width:500px;margin:0 auto}
.hero-badge{display:inline-block;background:var(--gradient);color:white;padding:0.4rem 1.2rem;border-radius:20px;font-size:0.85rem;font-weight:600;margin-top:1rem;letter-spacing:1px}

/* Nav */
nav{padding:1.2rem 0;border-bottom:1px solid var(--border);display:flex;justify-content:space-between;align-items:center}
nav .logo{font-weight:900;font-size:1.4rem;color:var(--text);letter-spacing:2px;background:var(--gradient);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
nav .links a{margin-left:1.5rem;color:var(--muted);font-size:0.95rem;font-weight:500;transition:color 0.2s}
nav .links a:hover{color:var(--accent)}

/* Article cards */
.post-list{list-style:none;padding:1.5rem 0;display:grid;gap:1.5rem}
.post-card{background:var(--bg2);border:1px solid var(--border);border-radius:12px;padding:1.5rem;transition:transform 0.2s,border-color 0.2s}
.post-card:hover{transform:translateY(-2px);border-color:var(--accent)}
.post-card a{font-size:1.2rem;font-weight:700;color:var(--text);display:block;margin-bottom:0.4rem}
.post-card a:hover{color:var(--accent)}
.post-card .date{font-size:0.8rem;color:var(--muted);text-transform:uppercase;letter-spacing:1px}
.post-card .excerpt{color:var(--muted);margin-top:0.5rem;font-size:0.95rem}
.post-card img{width:100%;height:200px;object-fit:cover;border-radius:8px;margin-bottom:1rem}

/* Article */
article{padding:2.5rem 0}
article h1{color:var(--text);font-size:2.2rem}
article p{font-size:1.05rem;line-height:1.8}
article img{margin:1.5rem 0;box-shadow:0 4px 20px rgba(0,0,0,0.3)}

/* Product box */
.product-box{background:var(--bg2);border:1px solid var(--border);border-radius:12px;padding:1.5rem;margin:2rem 0;position:relative;overflow:hidden}
.product-box::before{content:"";position:absolute;top:0;left:0;width:4px;height:100%;background:var(--gradient)}
.product-box h3{margin-top:0;color:var(--text);font-size:1.2rem}
.product-box .rating{color:var(--accent);font-weight:700;margin-bottom:0.5rem}
.cta-button{display:inline-block;background:var(--gradient);color:white;padding:0.7rem 1.8rem;border-radius:8px;font-weight:700;margin-top:0.8rem;transition:opacity 0.2s;text-decoration:none}
.cta-button:hover{opacity:0.85}

/* Footer */
footer{text-align:center;padding:2.5rem 0;color:var(--muted);font-size:0.85rem;border-top:1px solid var(--border);margin-top:3rem}

/* Responsive */
@media(max-width:600px){
  .hero h1{font-size:2.2rem}
  .hero .tagline{font-size:1.1rem}
  .hero-img{height:280px}
  h1{font-size:1.8rem}
}
""")
print("CSS upgraded")

# Upgraded home page with hero image
with open(b + "/src/pages/index.astro", "w") as f:
    f.write("""---
import BaseLayout from "../layouts/BaseLayout.astro";
import { getCollection } from "astro:content";
const posts = (await getCollection("blog")).sort((a, b) => new Date(b.data.date).getTime() - new Date(a.data.date).getTime());
---
<BaseLayout>
  <div class="hero">
    <img src="/images/hero.jpg" alt="Car detailing" class="hero-img" />
    <div class="hero-content">
      <h1>VOKRA</h1>
      <p class="tagline">The Detail Standard</p>
      <p class="subtitle">Expert car detailing guides, honest product reviews, and pro tips to keep your ride looking showroom fresh.</p>
      <span class="hero-badge">HONEST REVIEWS ONLY</span>
    </div>
  </div>
  <h2 style="margin-bottom:1rem;">Latest Articles</h2>
  <ul class="post-list">
    {posts.map(post => (
      <li class="post-card">
        <a href={"/blog/" + post.id}>{post.data.title}</a>
        <div class="date">{post.data.date}</div>
        <div class="excerpt">{post.data.description}</div>
      </li>
    ))}
  </ul>
</BaseLayout>
""")
print("Home page upgraded with hero")

# Upgraded about page
with open(b + "/src/pages/about.astro", "w") as f:
    f.write("""---
import BaseLayout from "../layouts/BaseLayout.astro";
---
<BaseLayout title="About">
  <article>
    <h1>About Vokra</h1>
    <img src="/images/detailing-products.jpg" alt="Detailing products" style="margin-bottom:2rem;" />
    <p>Vokra is built for car enthusiasts who take pride in their ride. We test products, write honest reviews, and create guides that actually help you get results.</p>
    <p>No fluff. No paid rankings. Just real recommendations from people who spend their weekends in the garage with a polisher in hand.</p>
    <h2>What We Cover</h2>
    <ul>
      <li><strong>Product Reviews</strong> - Ceramic coatings, polishers, soaps, waxes, and everything in between</li>
      <li><strong>How-To Guides</strong> - Step-by-step detailing techniques for beginners and pros</li>
      <li><strong>Comparisons</strong> - Head-to-head matchups so you know exactly what to buy</li>
    </ul>
    <h2>Why Trust Us?</h2>
    <p>We buy products with our own money. We test them on our own cars. If something sucks, we say it sucks. Our goal is to save you money and get you better results.</p>
  </article>
</BaseLayout>
""")
print("About page upgraded")

print("ALL UPGRADES DONE")
