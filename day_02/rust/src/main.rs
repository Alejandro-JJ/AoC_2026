use std::collections::HashMap;
use std::fs;

// Function to calculate distance between two letters
fn step_size(c1: char, c2: char) -> i32 {
    
    let mut char_pos: HashMap <char, i32> = HashMap::new();
    char_pos.insert('r', 0);
    char_pos.insert('o', 1);
    char_pos.insert('y', 2);
    char_pos.insert('g', 3);
    char_pos.insert('b', 4);
    char_pos.insert('v', 5);

    /*  We need a reference to the key &, and we de-reference afterwards
    .get returns an Option, either Some or None
    depending on whether the key exists in the Map */
    let dist: i32 = *char_pos.get(&c2).unwrap() - *char_pos.get(&c1).unwrap();
    
    // return keyword is not necessary, omitting semicolon is enough
    if dist < 1 {
        dist + 6
    }
    else {
        dist
    }

}


fn main() {
    // Load data
    let input = fs::read_to_string("/home/alejandro/Documents/Code/AoC_2026/day_02/input.txt")
    .expect("Nope!");

    // Can I separate it as individual chars?
    let mut path: Vec<char> = input
    .chars()
    .collect();
    //println!("{:?}", path);

    // We start at r ALWAYS, need to append that letter
    path.insert(0, 'r');

    let mut sol = 0;
    for i in 0..path.len()-1 {
        sol += step_size(path[i], path[i+1])
    }
    println!("{}", sol)

}
