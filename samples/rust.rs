#[derive(Debug)]
struct Cup<'a> {
    flavor: &'a str,
    shots: u8,
}

impl Cup<'_> {
    fn brew(&self) -> String {
        format!("{}: {} shots", self.flavor, self.shots)
    }
}

fn main() {
    let cup = Cup { flavor: "Ristretto", shots: 1 };
    println!("{}", cup.brew());
}
