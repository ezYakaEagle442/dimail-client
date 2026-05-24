#!/usr/bin/perl

use strict;

print "# This file have been generated automaticaly. Do not edit it manualy.\n";
while (my $line = <>) {
	$line =~ s/\bawait\s+//g;
	$line =~ s/\basync\s+//g;
	$line =~ s/\bAsyncClient\b/Client/g;
	$line =~ s/\basyncio_detailed\b/sync_detailed/g;
	$line =~ s/\basyncio\b/sync/g;
	print $line;
}
