/* launcher.c — a tiny ELF that exec()s a Python script (an Atheris harness or the test runner),
 * forwarding argv. Mayhem needs an ELF `cmd:`; emot is pure Python, so the harness is a .py and this
 * is the ELF Mayhem launches. It is dynamically linked so verify-repo's LD_PRELOAD sabotage can
 * neuter it. PY_SCRIPT is set at compile time by build.sh. */
#include <stdlib.h>
#include <unistd.h>

#ifndef PY_SCRIPT
#error "PY_SCRIPT must be defined"
#endif

int main(int argc, char **argv) {
    char **nv = (char **)malloc((size_t)(argc + 2) * sizeof(char *));
    if (!nv) return 1;
    nv[0] = (char *)"python3";
    nv[1] = (char *)PY_SCRIPT;
    for (int i = 1; i < argc; i++) nv[i + 1] = argv[i];
    nv[argc + 1] = NULL;
    execvp("python3", nv);
    return 127;
}
