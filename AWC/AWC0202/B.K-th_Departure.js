const fs = require('fs');

function main() {
    const tokens = fs.readFileSync(0, 'utf-8').trim().split(/\s+/);
    if (tokens[0] === '') return;

    let ptr = 0;
    const next = () => tokens[ptr++];
    const nextInt = () => Number(tokens[ptr++]);
    const nextBig = () => BigInt(tokens[ptr++]);

    const N = nextInt();
    const K = nextInt();
    const S = next();
    let Count = 0;
    let ans = 0;
    
    for (let i=0; i<N; ++i) {
      if (S[i] === 'S') {Count++;}
      if (Count === K) {
        ans = i + 1;
        break;
      }
    }
    ans = ans != 0 ? ans : -1;
    console.log(ans);
}

main();
