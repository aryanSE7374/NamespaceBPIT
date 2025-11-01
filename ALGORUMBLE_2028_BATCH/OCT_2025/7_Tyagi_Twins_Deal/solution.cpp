#include<bits/stdc++.h>
using namespace std;
const long long mod=1e9+7,INF=1e18;
#define ll long long
#define line cout<<"\n";
#define flush cout<<endl;
#define pll pair<ll,ll>
#define x first
#define y second
#define p_all(arr) for(auto i:arr){cout<<i<<" ";}cout<<"\n";
int main()
{
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);cout.tie(NULL);
    // ll t=1;
    // cin>>t; // Removed test case loop
    vector<ll> prd(1,1);
    ll pr=2;
    while(pr<=1e18)
    {
        prd.push_back(pr);
        pr=2LL*pr;
    }
    // for(ll test=1;test<=t;test++) // Removed test case loop
    // {
        ll n,k;
        cin>>n>>k;

        // Check for k > 2^(n-1)
        unsigned long long total_plans = (n == 1) ? 1 : (1ULL << (n - 1));
        if (k > total_plans) {
             cout<<"-1\n";
             return 0;
        }

        k--;
        int flag=0;
        vector<ll> vis(n+1,0);
        while(k)
        {
            ll itr=upper_bound(prd.begin(),prd.end(),k)-prd.begin();
            // This check is technically also for k > total_plans,
            // but the explicit check above is clearer.
            if(itr>=n)
            {
                flag=1; break;
            }
            itr--;
            k-=prd[itr];
            vis[n-itr]=1;
        }
        if(flag)
        {
            cout<<"-1\n";
            return 0; // Changed from continue
        }
        vector<ll> ans(n+1);
        for(int i=0;i<=n;i++)
        ans[i]=i;
        for(int i=1;i<=n;)
        {
            ll j=i+1;
            while(j<=n&&vis[j])
            {
                j++;
            }
            reverse(ans.begin()+i,ans.begin()+j);
            i=j;
        }
        for(int i=1;i<=n;i++)
        cout<<ans[i]<<" ";
        cout<<"\n";
    // }
    return 0;
}

