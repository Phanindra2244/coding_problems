class Solution {
    public String replaceDigits(String s) {
        StringBuilder l = new StringBuilder(s);
        StringBuilder ans=new StringBuilder();
        for(int i = 0;i < s.length(); i++)
        {
        
            if(Character.isLetter(l.charAt(i)))
            {
                ans.append(l.charAt(i));
            }
            else
            {
                int c=l.charAt(i)-'0';
                char k=l.charAt(i-1);
                ans.append((char)(k+c));
            }
        }
        return ans.toString();
    }
}