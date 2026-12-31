class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target){
        unordered_map<int,int>mp;
        for (int i =0; i<nums.size(); i++){
            int s = target-nums[i];
            if (mp.find(s)!=mp.end()){
                return {mp[s],i};
            }
            mp[nums[i]]=i;

        }
        return {};
    }

};
//second approach 

/*class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        for(int i=0;i<nums.size();i++){
            for (int j =i+1;j<nums.size();j++){
                if (nums[j]==target-nums[i]){
                    return {i,j};
                }
            }
        }
        return {};
    }
};*/