package main

import "fmt"

type Cup struct {
    Flavor string
    Shots int
}

func (c Cup) Brew() string {
    // Format a small greeting.
    return fmt.Sprintf("%s: %d shots", c.Flavor, c.Shots)
}

func main() {
    cup := Cup{Flavor: "Lungo", Shots: 2}
    fmt.Println(cup.Brew())
}
