func twoSum(nums []int, target int) []int {
	idxMap := make(map[int]int)

	for i, v := range nums {
		d := target-v
		j, ok := idxMap[d]
		if ok {
			return []int{j, i}
		}
		idxMap[v] = i
	}
	return nil
}