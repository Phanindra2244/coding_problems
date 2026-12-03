class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        int n=nums.size();
     int l=0;
     int r=k-1;
     int sum=INT_MIN;
     int s=0;
     for(int i=l;i<=r;i++)
     {
        s+=nums[i];
     }
     sum=s;
     while(r<n-1)
     {
        s-=nums[l];
        l++;
        r++;
        s+=nums[r];
        sum=max(s,sum);
      }
      return (double)sum/k;
    }
};