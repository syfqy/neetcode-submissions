func twoSum(nums []int, target int) []int {
	idxMap := make(map[int]int)

	for i, v := range(nums) {
		idxMap[v] = i
		d := target-v
		j, ok := idxMap[v] 
		if ok {
			return j
		}
	}
}