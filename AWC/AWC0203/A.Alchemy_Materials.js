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
    const S = next();
    let ans = 0;
    
    for (let i=0; i<N; i++) {
      if (S[i] === 'G') {ans += 3}
      else if (S[i] === 'S') {ans += 2}
      else {ans += 1}
    }

    console.log(ans);
}

main();
