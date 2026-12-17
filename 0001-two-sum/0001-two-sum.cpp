class Solution {
public:
    vector<int> twoSum(vector<int>& num, int target) {
        
        //create a vector of array
        vector<pair<int, int>> arr;

        //store every element with its index
        for(int i = 0; i < num.size(); i++){
            arr.push_back({num[i], i});
        }

        //sort the vector according to its value
        sort(arr.begin(), arr.end());

        //Two pointers
        int left = 0;
        int right = arr.size() - 1;

        while(left < right){
            int sum = arr[left].first + arr[right].first;

            if(sum == target){
                return{arr[left].second,arr[right].second};
            }
            else if(sum < target){
                left++;
            }
            else{
                right--;
            }
        }
        return{};
    }
};