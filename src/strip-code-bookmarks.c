// SPDX-License-Identifier: MIT
#define _POSIX_C_SOURCE 200809L
#include <glib.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv)
{
	if (argc != 2) {
		fprintf(stderr, "usage: %s <file>\n", argv[0]);
	}

	FILE *stream = fopen(argv[1], "r");
	if (!stream) {
		fprintf(stderr, "cannot open file %s\n", argv[0]);
	}

	char *line = NULL; size_t len = 0;
	while (getline(&line, &len, stream) != -1) {
		char *p = strrchr(line, '\n');
		if (p) {
			*p = '\0';
		}
		if (!strncmp(line, "##! [", 5) || !strncmp(line, "<!-- [", 6)) {
			/* noop */
		} else {
			printf("%s\n", line);
		}
	}
	free(line);
	fclose(stream);
}
