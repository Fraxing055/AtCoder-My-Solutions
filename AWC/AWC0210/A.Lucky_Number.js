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
    const K = nextInt();
    const S = next();
    let count = 0
    
    for (let i=0; i<N; ++i) {
      if (S[i] === '7') {count++;}
      if (count === K) {break;}
    }
    
    console.log(count === K ? "Yes" : "No");
}

main();
