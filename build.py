"""Build the three static pages from small shared components. No dependencies."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
# TODO: Replace the placeholder domain with the final company domain before launch.
CONTACT_EMAIL = 'founders@impossibleCS.com'

def header(page):
    links = [('index.html', 'Overview'), ('progress.html', 'Phases &amp; progress'), ('languages.html', 'Languages')]
    nav = ''.join(f'<a href="{url}"' + (' aria-current="page"' if url == page else '') + f'>{label}</a>' for url, label in links)
    return f'<a class="skip" href="#main">Skip to content</a><header class="container header"><a class="wordmark" href="index.html" aria-label="Impossible home">impossible<span>/</span></a><nav class="nav" aria-label="Main navigation">{nav}</nav><a class="header-contact" href="#contact">Get in touch <span aria-hidden="true">↗</span></a></header>'

def footer():
    return f'''<footer class="container footer" id="contact">
<div class="contact"><h2>Tell us about your workload.</h2><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL} <span aria-hidden="true">↗</span></a></div>
<div class="footer-index">
  <a class="wordmark" href="index.html">impossible<span>/</span></a>
  <nav aria-label="Footer"><a href="index.html#products">Products</a><a href="index.html#journey">How it works</a><a href="progress.html">Phases &amp; progress</a><a href="languages.html">Languages</a></nav>
</div>
<div class="footer-bottom"><span>© 2026 Impossible.</span><span>Qualcomm and NVIDIA trademarks belong to their owners.</span><a href="#main">Back to top</a></div><p class="photo-credit">Landscape by <a href="https://unsplash.com/photos/3sc0AFcKoAo">Pascal Debrunner on Unsplash</a>. Original laptop and chip models released under <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>.</p></footer>'''

def page(filename, title, description, content, script=''):
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{escape(description)}"><meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><title>{escape(title)}</title><link rel="stylesheet" href="styles.css"></head><body data-page="{filename.removesuffix('.html')}">{header(filename)}<main id="main">{content}</main>{footer()}<script src="surfaces.js" defer></script>{script}</body></html>'''
    (DIST / filename).write_text(html, encoding='utf-8')

kernel = '''<div class="source-record surface" data-sheen>
  <div class="code">
    <div class="file-label"><span>vector_add.cu</span><span>CUDA C++</span></div>
    <pre><code><span class="code-line"><span class="syntax">__global__ void</span> vector_add(</span><span class="code-line">    const float* a, const float* b,</span><span class="code-line">    float* out, int n) {</span><span class="code-line">  int i = blockIdx.x * blockDim.x</span><span class="code-line">        + threadIdx.x;</span><span class="code-line">  <span class="syntax-warm">if</span> (i &lt; n) out[i] = a[i] + b[i];</span><span class="code-line">}</span></code></pre>
  </div>
  <div class="record">
    <div class="route"><span>CUDA</span><i aria-hidden="true"></i><span>Rust IR</span><i aria-hidden="true"></i><span>LLVM</span><i aria-hidden="true"></i><span>Hexagon</span></div>
    <p><strong>Source-to-simulator verified</strong>Bounded FP32 vector add. Broader CUDA compatibility remains planned.</p>
  </div>
</div>'''

motion = (ROOT / 'motion-fragment.html').read_text(encoding='utf-8')

page('index.html', 'Impossible | Commercial AI Compiler & Runtime', 'Impossible builds commercial CUDA-to-Hexagon compiler and local inference runtime tooling for enterprise and edge AI teams.', f'''
<div class="dusk-scene"><img class="landscape" src="assets/dusk-mountains.jpg" alt="Sunset above forested mountain ridges and a valley of fog" width="2400" height="1600" fetchpriority="high"><div class="landscape-scrim"></div></div>
<section class="container hero" aria-labelledby="hero-heading">
  <div class="hero-copy">
    <h1 id="hero-heading">Same CUDA.<br><span>New horizons.</span></h1>
    <p>We’re building a CUDA compiler and local inference runtime for enterprise and edge AI teams targeting Qualcomm Hexagon NPUs.</p>
    <div class="actions"><a class="button" href="#journey">See how it works <span aria-hidden="true">↓</span></a><a class="text-link" href="#products">Explore products</a></div>
  </div>
  <figure class="hero-product">
    <div class="source-snippet surface" data-sheen>
      <div class="file-label"><span>vector_add.cu</span><span>CUDA C++</span></div>
      <code><span class="syntax-warm">if</span> (i &lt; n) out[i] = <span class="syntax">a[i] + b[i]</span>;</code>
    </div>
    <img class="hero-silicon" src="assets/silicon-studio.webp" alt="Illustrated NPU with a sapphire glass cover and gold connections" width="1200" height="1120" fetchpriority="high">
    <figcaption><div class="route"><span>CUDA</span><i></i><span>Rust IR</span><i></i><span>LLVM</span><i></i><span>Hexagon</span></div>
      <a href="languages.html#cuda-contract">FP32 vector add verified on the v75 simulator <span aria-hidden="true">↗</span></a>
    </figcaption>
  </figure>
</section>
<section id="products" class="container section products">
  <div class="section-head"><h2>Local AI on Snapdragon</h2><p>We’re planning commercial tools and engineering support for on-device inference, starting with Snapdragon X2 Elite.</p></div>
  <div class="offerings">
    <article>
      <svg aria-hidden="true" viewBox="0 0 40 40"><path d="m3 13 17-9 17 9-17 9zM3 20l17 9 17-9M3 27l17 9 17-9"/></svg>
      <h3>Runtime licensing</h3><p>Embed the runtime in your application to run supported workloads on the Hexagon NPU.</p>
    </article>
    <article>
      <svg aria-hidden="true" viewBox="0 0 40 40"><rect x="8" y="8" width="24" height="24" rx="4"/><path d="M14 3v5m6-5v5m6-5v5M14 32v5m6-5v5m6-5v5M3 14h5m-5 6h5m-5 6h5m24-12h5m-5 6h5m-5 6h5M14 20l4 4 8-8"/></svg>
      <h3>Hardware qualification SDKs</h3><p>Check model outputs against a reference and measure latency and throughput on your target hardware.</p>
    </article>
    <article>
      <svg aria-hidden="true" viewBox="0 0 40 40"><path d="m5 12 15-8 15 8v16l-15 8-15-8zM5 12l15 8 15-8M20 20v16M12.5 8l15 8v7"/></svg>
      <h3>Model deployment support</h3><p>Work with our engineers to adapt a custom model and integrate it into your application.</p>
    </article>
  </div>
</section>
{motion}
<section class="vision-section" id="finished"><div class="container vision-layout">
  <div class="vision-intro"><h2>What’s planned for release</h2><a href="progress.html#roadmap">View the roadmap <span aria-hidden="true">↗</span></a></div>
  <dl class="vision-list">
    <div><dt>Model inputs</dt><dd>Supported CUDA source and versioned PyTorch and ONNX adapters will share one intermediate representation and runtime.</dd></div>
    <div><dt>Native interfaces</dt><dd>Rust and C/C++ APIs will connect applications to vision, language, speech and multimodal pipelines.</dd></div>
    <div><dt>Performance data</dt><dd>Device reports will document operation placement, fallback behavior, correctness, latency and throughput.</dd></div>
  </dl>
</div></section>
<section class="container section today">
  <div><span class="live-status">Phase 4 in progress</span><h2>Inference alpha</h2></div>
  <div><p>Phases 0–3 are complete within their defined scope. We’ve run a multilayer perceptron on physical hardware. Full model support and device performance still need qualification.</p>
    <div class="today-links"><a href="progress.html#phase-four">Phase 4 results <span aria-hidden="true">↗</span></a><a href="languages.html">Compiler architecture <span aria-hidden="true">↗</span></a></div>
  </div>
</section>''', '<script type="importmap">{"imports":{"three":"./vendor/three.module.js"}}</script><script type="module" src="journey.js"></script>')

phases = [
('00','Scope & feasibility','complete','Workload contracts, toolchain feasibility and reference-target planning.'),
('01','Upstream baselines','complete','Native reference execution and reproducible measurement methodology.'),
('02','Portable foundation','complete','Bounded IR, CPU runtime and project LLVM-v75 simulator execution.'),
('03','CUDA translation','complete','Standalone FP32 vector-add source imports and passes the simulator gate.'),
('04','Inference alpha','active','Physical MLP execution and host integration exist. Full vision, deployment and performance gates remain open.'),
('05','Embeddings & vision','planned','Framework/model integration and the W01 to W05 application pipelines.'),
('06','Local language models','planned','W06 prefill, decode, cache state and application integration.'),
('07','Speech & audio','planned','W07 to W09 recognition, streaming audio and speech generation.'),
('08','Diffusion & multimodal','planned','W10 to W12 diffusion, vision-language and video pipelines.'),
('09','Hardware portability','planned','Another Qualcomm generation and an independent second-vendor backend.'),
('10','Production hardening','planned','Compatibility gaps, sustained behavior and deployment qualification.'),
('11','Final audit & release','planned','Audit correctness, placement, workloads, performance and release evidence.')]
labels = {'complete':'Complete (bounded)', 'active':'In progress', 'planned':'Planned'}
rows = ''.join(f'<article class="phase" data-status="{status}"><span class="phase-num">{num}</span><div><h3>{title}</h3><p>{desc}</p></div><span class="phase-status">{labels[status]}</span></article>' for num,title,status,desc in phases)
phase_rail = ''.join(f'<span data-status="{status}"><b>{num}</b></span>' for num,_,status,_ in phases)
page('progress.html','Phases & progress | Impossible','Impossible’s twelve-phase commercial compiler and local inference runtime roadmap, with completed foundations, active inference work and planned qualification.',f'''
<section class="container inner-hero progress-hero">
  <div class="inner-copy"><h1>Product roadmap</h1><p>Track the compiler and runtime through twelve phases, from the first CUDA kernel to release qualification.</p><div class="actions"><a class="button" href="#roadmap">Explore the phases <span aria-hidden="true">↓</span></a><a class="text-link" href="#phase-four">Inside phase 4</a></div></div>
  <div class="phase-feature surface" data-sheen>
    <div class="phase-feature-head"><span>Current focus</span><span class="live-status">In progress</span></div>
    <div class="phase-feature-title"><span class="phase-figure">04</span><h2>Inference<br>alpha</h2></div>
    <p>A multilayer perceptron (MLP) has run on physical hardware.</p>
    <div class="phase-rail" role="img" aria-label="Twelve phases. Phases 0 through 3 are complete within their bounded scope. Phase 4 is active. Phases 5 through 11 are planned.">{phase_rail}</div>
  </div>
  <div class="phase-summary"><div><span>Completed gates</span><strong>Phases 0 through 3</strong></div><div><span>Target platform</span><strong>Qualcomm Hexagon</strong></div><div><span>Roadmap snapshot</span><strong>1 November 2026</strong></div></div>
</section>
<section class="container section" id="phase-four">
  <div class="section-head"><h2>Phase 4 qualification</h2><p>28 work packages are complete and 16 remain. Each takes a different amount of work, so the counts don’t translate into a percentage.</p></div>
  <div class="evidence">
    <article><h3>Demonstrated</h3><p>CPU reference models, MLP execution on hardware, Rust FastRPC transport and limited host integration.</p></article>
    <article><h3>Still open</h3><p>Full vision workloads, broader operation placement, deployment and performance measurements on hardware.</p></article>
  </div>
  <p class="note">Phase 4 closes when all required tasks and the exit gate pass. Simulator results alone cannot establish device performance.</p>
</section>
<section class="container section" id="roadmap"><div class="section-head"><h2>Development phases</h2><p>Phases can overlap. Each has its own criteria for completion.</p></div><div class="filter" role="group" aria-label="Filter phases" hidden><button type="button" data-filter="all" aria-pressed="true">All phases</button><button type="button" data-filter="complete" aria-pressed="false">Complete</button><button type="button" data-filter="active" aria-pressed="false">In progress</button><button type="button" data-filter="planned" aria-pressed="false">Planned</button></div><div class="phase-list">{rows}</div><div class="roadmap-foot"><p id="filter-status" role="status"></p><a href="index.html#finished">Planned release features <span aria-hidden="true">↗</span></a></div></section>''','<script src="progress.js" defer></script>')

page('languages.html','Languages & CUDA support | Impossible','The compiler stack behind Impossible’s commercial CUDA-to-Hexagon tooling: Rust, CUDA C++, LLVM, C and Python.',f'''
<section class="container inner-hero languages-hero">
  <div class="inner-copy"><h1>Inside the compiler</h1><p>Rust checks the intermediate representation. LLVM turns it into native Hexagon instructions.</p><div class="actions"><a class="button" href="#language-stack">Explore the stack <span aria-hidden="true">↓</span></a><a class="text-link" href="#cuda-contract">See supported CUDA</a></div></div>
  <figure class="architecture-art"><img src="assets/compiler-studio.webp" alt="Glass layers labelled CUDA C++, Rust IR, LLVM IR and Hexagon above an illustrated NPU" width="1200" height="1120"></figure>
</section>
<section class="container section" id="language-stack"><h2>Languages and tools</h2>
  <div class="language-stack">
    <article><div><span>Input</span><h3>CUDA C++</h3></div><code>__global__ void vector_add(…)</code><p>Clang analyzes the bounded FP32 vector-add source shape.</p></article>
    <article><div><span>Compiler &amp; runtime</span><h3>Rust</h3></div><code>Operation::Add</code><p>Owns the frontend, IR, verification, lowering and runtime.</p></article>
    <article><div><span>Native boundary</span><h3>C</h3></div><code>cuda_npu_add(a, b, out + 1);</code><p>Connects generated target entries and host interfaces to native execution.</p></article>
    <article><div><span>Tooling</span><h3>Python</h3></div><span class="tooling-role">Export · Measure · Verify</span><p>Supports model export, evidence checks and benchmark workflows.</p></article>
  </div>
</section>
<section class="container section" id="cuda-contract"><div class="section-head"><h2>CUDA v0 support</h2><p>Standalone CUDA v0 is verified for source import, CPU execution and Hexagon v75 simulation.</p></div><div class="contract-layout">{kernel}<dl class="spec"><div class="spec-row"><dt>Source</dt><dd>One FP32 vector-add kernel with two inputs and one output.</dd></div><div class="spec-row"><dt>Launch</dt><dd>1D indexing with checked extents and buffer bindings.</dd></div><div class="spec-row"><dt>Numerics</dt><dd>StrictF32. No implicit precision changes.</dd></div><div class="spec-row"><dt>Rejection</dt><dd>Diagnostics for unsupported constructs, including atomics, barriers and warp operations.</dd></div></dl></div></section>
<section class="container section"><h2>Compatibility questions</h2><details><summary>Can I run an existing CUDA application unchanged?</summary><p>No. V0 imports standalone kernels. Phase 4 has separate host adapters.</p></details><details><summary>How do LLVM and QNN fit in?</summary><p>LLVM generates native code. The separate QNN lowering path is still in development.</p></details><details><summary>Which models can I deploy?</summary><p>Phase 4 has demonstrated MLP execution on hardware. Broader model support still needs qualification.</p></details><p class="note"><a href="progress.html">View the roadmap</a></p></section>''')

print('Built three pages. No Markdown download links.')
