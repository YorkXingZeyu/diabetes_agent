# -*- coding: utf-8 -*-
"""Footer and script"""

FOOTER = """
<!-- ═══════════════════════ FOOTER ═══════════════════════ -->
<footer>
  <p style="font-size:1rem;margin-bottom:.5rem">&#x1F3E5; AI&#x533B;&#x7597;&#x7BA1;&#x7406; &middot; MBA&#x4E13;&#x4E1A;&#x8BFE;&#x7A0B;</p>
  <p>&#x7CD6;&#x5C0F;&#x667A; &times; Claude Code &times; &#x6570;&#x5B57;&#x5065;&#x5EB7;&#x7BA1;&#x7406;&#x5B9E;&#x8DF5;</p>
  <p>&#x672C;&#x8BFE;&#x7A0B;&#x4EC5;&#x4F9B;&#x6559;&#x5B66;&#x8BA8;&#x8BBA;&#x4F7F;&#x7528;&#xFF0C;&#x6240;&#x6709;&#x6570;&#x636E;&#x4E0E;&#x6848;&#x4F8B;&#x5747;&#x6CE8;&#x660E;&#x539F;&#x59CB;&#x6765;&#x6E90;&#xFF0C;&#x5982;&#x6709;&#x66F4;&#x65B0;&#x8BF7;&#x53C2;&#x9605;&#x539F;&#x6587;&#x732E;</p>
  <p style="margin-top:.8rem;font-size:.75rem;opacity:.6">&#x6570;&#x636E;&#x622A;&#x6B62;&#x65E5;&#x671F;&#xFF1A;2025&#x5E74; &middot; &#x8BFE;&#x7A0B;&#x7248;&#x672C;&#xFF1A;v3.0 &middot; &#x533B;&#x7597;&#x5065;&#x5EB7;&#x7BA1;&#x7406; MBA &middot; 2026</p>
</footer>

<script>
// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(function(a){
  a.addEventListener('click', function(e){
    e.preventDefault();
    var el = document.querySelector(a.getAttribute('href'));
    if(el) el.scrollIntoView({behavior:'smooth', block:'start'});
  });
});

// Active nav highlight on scroll
(function(){
  var sections = document.querySelectorAll('section[id^="ch"]');
  var navLinks = document.querySelectorAll('nav a[href^="#"]');
  if(!sections.length || !navLinks.length) return;

  var observer = new IntersectionObserver(function(entries){
    entries.forEach(function(entry){
      if(entry.isIntersecting){
        navLinks.forEach(function(l){
          if(l.getAttribute('href') === '#' + entry.target.id){
            l.style.color = '#fff';
            l.style.background = 'rgba(255,255,255,.15)';
          } else {
            l.style.color = '#93c5fd';
            l.style.background = 'transparent';
          }
        });
      }
    });
  }, {threshold: 0.15, rootMargin: '-54px 0px 0px 0px'});

  sections.forEach(function(s){ observer.observe(s); });
})();

// Print helper - add page breaks before each chapter when printing
if(window.matchMedia){
  var mql = window.matchMedia('print');
  mql.addListener(function(){
    document.querySelectorAll('section[id^="ch"]').forEach(function(s){
      s.style.pageBreakBefore = 'always';
    });
  });
}
</script>

</body>
</html>
"""

with open(r"C:\Users\ROG\diabetes_agent\build_parts\footer.html", "w", encoding="utf-8") as f:
    f.write(FOOTER)
print("footer.html OK", len(FOOTER.encode('utf-8')))
