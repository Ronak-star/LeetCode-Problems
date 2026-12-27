class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int insertPos = 0;
        
        // Shift all non-zero elements to the front in-place
        for (int i = 0; i < nums.size(); i++) {
            if (nums[i] != 0) {
                nums[insertPos] = nums[i];
                insertPos++;
            }
        }
        
        // Fill the remaining positions with zeroes
        for (int i = insertPos; i < nums.size(); i++) {
            nums[i] = 0;
        }
    }
};