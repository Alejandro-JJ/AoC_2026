// Use standard function library for file system
use std::fs;
use std::collections::HashMap;

// Main is always entry point for compiler
fn main() {
    // read_to_string must return <String, std::io::Error>
    // So we append the error
    let input = fs::read_to_string("/home/alejandro/Documents/Code/AoC_2026/day_01/input.txt")
    .expect("Error reading!");
    // print!("{}", numbers);

    // I populate a list with the strings we have read
    // Calling unwrap extracts the "ok value" from the parsing
    // collect() gathers all items from the iterator
    let nums: Vec<i32> = input
    .lines()
    .map(|x| x.parse::<i32>().unwrap())
    .collect();

    // Populating a HashMap with number, count
    let mut counts: HashMap<i32, i32> = HashMap::new();
    // The most strange syntax until now: referencing with &
    // If we dont de-reference, the for loop "consumes" the 
    // array as we iterate over it
    // We de-reference later with *

    for num in &nums{
        // Also, we de-reference the mutable coming from
        // .or_insert, so we modify the actual value
        *counts.entry(*num).or_insert(0) += 1;
    }
    println!("{:?}", counts);

    // Convert HashMap to tuples
    let mut count_tuples: Vec<(i32, i32)> = counts
    .iter()
    .map(|(&key, &value)| (key, value))
    .collect();

    // Sor the HashMap by value (not key!)
    // Similar to python with a custom comparator
    // cmp expects a reference to the value, so I use &
    count_tuples.sort_by(|a, b| b.1.cmp(&a.1));
    println!("{:?}", count_tuples);

    // Take three first and three last
    let mut sol1: i32 = 1;
    let mut sol2: i32 = 1;
    for i in 0..3 {
        sol1 *= count_tuples[i].0;
        sol2 *= count_tuples[count_tuples.len()-1-i].0;
    }
    // Printing vars is similar to fstrings in python
    println!("Solution P1: {}", sol1);
    println!("Solution P2: {}", sol2);

}
