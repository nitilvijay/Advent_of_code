package main
import (
	"fmt"
	"bufio"
	"os"
	"strconv"
)

func main() {
	f, err := os.Open("1_input.txt")
	if err != nil {
		fmt.Println(err)
		return
	}
	defer f.Close()

	scanner  := bufio.NewScanner(f)
	for scanner.Scan() {
		line := scanner.Text()
		n, err := strconv.Atoi(line)
		if err != nil {
			fmt.Println(err)
			return
		}
		
	}
}