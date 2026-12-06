const fs = require('fs');

function main() {
    const tokens = fs.readFileSync(0, 'utf-8').trim().split(/\s+/);
    if (tokens[0] === '') return;

    let ptr = 0;
    const next = () => tokens[ptr++];
    const nextInt = () => Number(tokens[ptr++]);
    const nextBig = () => BigInt(tokens[ptr++]);
    const nextInts = (n) => Array.from({ length: n }, () => nextInt());

    // START
    
    const N = nextInt();
    let A = nextInts(N);
    
    A.sort((x, y) => y - x);
    const maxA = A[0];
    for (let i=0; i<N; ++i) {
      if (A[i] != maxA) {
        ans = A[i];
        break;
      }
    }

    console.log(ans);
}

main();
