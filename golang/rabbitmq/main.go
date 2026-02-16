package main

import (
	"fmt"
	"time"
)

func main() {
	start_time := time.Now()

	list := []string{"apple", "banana", "cherry"}

	for i, fruit := range list {
		fmt.Printf("Index: %d, Fruit: %s\n", i, fruit)
	}
	end_time := time.Now()

	elapsed_time := end_time.Sub(start_time)
	fmt.Printf("Elapsed time: %s\n", elapsed_time)
}
