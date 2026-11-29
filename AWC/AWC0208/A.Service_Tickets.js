const fs = require('fs');

function main() {
    const tokens = fs.readFileSync(0, 'utf-8').trim().split(/\s+/);
    if (tokens[0] === '') return;

    let ptr = 0;
    const next = () => tokens[ptr++];
    const nextInt = () => Number(tokens[ptr++]);
    const nextBig = () => BigInt(tokens[ptr++]);

    // START
    
    const N = nextInt();
    const M = nextInt();
    let ans = 0;
    
    for (let i=0; i<N; ++i) {
      let A = nextInt();
      ans += M > Math.floor(A / 100) ? Math.floor(A / 100) : M;
    }
    
    console.log(ans);
}

main();
