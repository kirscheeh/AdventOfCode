
my $input_file = "inputs/2026/day01.txt";

open my $handle, '<', $input_file;
my @lines = <$handle>;
close $handle;

my %occurrences;

for my $id (@lines) {
    chomp $id;

    if (exists $occurrences{$id}) {
        $occurrences{$id} = $occurrences{$id} + 1;
    }
    else {
        $occurrences{$id} = 1;
    }
}

my $counter_min = 3;
my $counter_max = scalar keys %occurrences;
$counter_max = $counter_max - 4;

my $min_product = 1;
my $max_product = 1;

my $counter = 0;
foreach my $id (sort { $occurrences{$a} <=> $occurrences{$b} } keys %occurrences) {

    if ($counter < $counter_min) {
        $min_product *= $id;
    }

    if ($counter > $counter_max) {
        $max_product *= $id;
    }

    $counter++;
}

print "Result 1: $max_product\n";
print "Result 2: $min_product\n";
