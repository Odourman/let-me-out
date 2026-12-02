/* Host-only Xvfb repair; no emulated timing or TIA register changes. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <SDL2/SDL.h>
int SDL_GetCurrentDisplayMode(int i, SDL_DisplayMode *m) {
    int (*real)(int, SDL_DisplayMode*)=dlsym(RTLD_NEXT,"SDL_GetCurrentDisplayMode");
    int rc=real(i,m);
    if(rc==0 && m->refresh_rate<=0) m->refresh_rate=60;
    return rc;
}

// Xvfb has no EDID; provide host GUI defaults only if SDL reports failure.
int SDL_GetDisplayDPI(int i,float *ddpi,float *hdpi,float *vdpi) {
 int (*real)(int,float*,float*,float*)=dlsym(RTLD_NEXT,"SDL_GetDisplayDPI");
 int rc=real(i,ddpi,hdpi,vdpi);
 if(rc!=0 || (ddpi&&*ddpi<=0) || (hdpi&&*hdpi<=0) || (vdpi&&*vdpi<=0)) {
  if(ddpi)*ddpi=96; if(hdpi)*hdpi=96; if(vdpi)*vdpi=96;
  return 0;
 }
 return rc;
}
