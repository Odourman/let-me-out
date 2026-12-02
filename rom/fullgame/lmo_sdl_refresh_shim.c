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
