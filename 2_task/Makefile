CC = gcc
CFLAGS = -Wall -Wextra -O2

all: victim1 victim2 virus

victim1: victim1.c
	$(CC) $(CFLAGS) -o victim1 victim1.c

victim2: victim2.c
	$(CC) $(CFLAGS) -o victim2 victim2.c

virus: virus.c
	$(CC) $(CFLAGS) -o virus virus.c

clean:
	rm -f victim1 victim2 virus
