### Initialization and run
```
cargo new <name>
cargo new <name> --vcs none // to avoid .git

rustc 
```

### Loops
```
for n in &ns {
    // borrowing and de-referencing
    println!("{:?}", *n) 
}

for i in 0..3 {
    do
}
```

### HashMap
```
use std::collections::HashMap;
let mut mapa: HashMap<char, i32> = HashMap::new();
mapa.insert('a', 1);
mapa.get(key)
```

### String
```
import std:fs;
let input = fs.read_to_string(<path>);
let letters: Vec<char> = input.chars().collect();

```