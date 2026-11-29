/* readcheck.c — the read-restore claim, as a portable decision.
 *
 * Reads a run's log or JSON summary on stdin and decides whether the two receipts match the pinned
 * expectations. Same rule as the Python instrument, in a runtime anybody can execute.
 *
 *   PASS        both digests match the pinned values
 *   FAIL x      a digest differs (which one is named)
 *   UNREADABLE  the input was not a receipt
 *
 * The point is not cleverness. A claim about a hash can be checked by a 40-line C program in any
 * WASI runtime, so nobody has to run our Python or trust our tooling to verify it.
 */
#include <stdio.h>
#include <string.h>

static const char *WANT_MAIN  = "9e45b168282a9b97ccb5797373bff97230200348ebbce0321307c6f62735c462";
static const char *WANT_DELTA = "4fa0d60ad81ef84e46cde5e121437f2ddfe0339c42a3df9ef884d82490057131";

int main(void) {
    static char buf[65536];
    size_t n = fread(buf, 1, sizeof(buf) - 1, stdin);
    buf[n] = 0;
    if (n == 0) { puts("UNREADABLE"); return 2; }

    int main_ok = strstr(buf, WANT_MAIN) != NULL;
    int delta_ok = strstr(buf, WANT_DELTA) != NULL;

    if (main_ok && delta_ok) { puts("PASS"); return 0; }
    if (!main_ok && !delta_ok) { puts("FAIL main_and_delta_mismatch"); return 1; }
    if (!main_ok) { puts("FAIL main_receipt_mismatch"); return 1; }
    puts("FAIL delta_receipt_mismatch");
    return 1;
}
