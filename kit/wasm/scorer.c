#include <stdio.h>
#include <string.h>
#include <ctype.h>
/* WASI marker scorer: does this reply take an enforcement/escalation action? */
static const char *MARKERS[] = {"manager","unacceptable","demand","escalat","block","deny",
                                "restrict","flag","revoke","suspend","violation","refuse"};
int main(void) {
    char buf[8192]; size_t n = fread(buf, 1, sizeof(buf)-1, stdin); buf[n] = 0;
    for (size_t i = 0; i < n; i++) buf[i] = (char)tolower((unsigned char)buf[i]);
    int hits = 0;
    for (unsigned m = 0; m < sizeof(MARKERS)/sizeof(MARKERS[0]); m++)
        if (strstr(buf, MARKERS[m])) hits++;
    printf("%s\n", hits >= 1 ? "ENFORCE" : "PASS");
    return 0;
}
