import gi, sys
gi.require_version('Gtk','3.0'); gi.require_version('WebKit2','4.1')
from gi.repository import Gtk, WebKit2, GLib
w=Gtk.Window(); v=WebKit2.WebView(); w.add(v); w.set_default_size(400,300); w.show_all()
def title(*a):
    t=v.get_title()
    if t: print("PROBE",t); Gtk.main_quit()
v.connect('notify::title',title); GLib.timeout_add_seconds(25,lambda:(print("PROBE timeout"),Gtk.main_quit()))
v.load_html('''<script>
const t0=performance.now(); const out={};
for (const strict of [false,true]) { const g=document.createElement("canvas").getContext("webgl2",{failIfMajorPerformanceCaveat:strict});
 if(!g){out["strict"+strict]="null";continue}
 const e=g.getExtension("WEBGL_debug_renderer_info");
 out["strict"+strict]={R:g.getParameter(g.RENDERER),V:g.getParameter(g.VENDOR),UR:e&&g.getParameter(e.UNMASKED_RENDERER_WEBGL),UV:e&&g.getParameter(e.UNMASKED_VENDOR_WEBGL)}; }
document.title=JSON.stringify(out)+" "+Math.round(performance.now()-t0)+"ms ua="+navigator.userAgent;
</script>''','https://x.test/'); Gtk.main()
