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
    let ans = "Yes";
    
    for (let i=0; i<N; ++i) {
      let X = nextInt();
      if (X >= 0) {
        ans = "No";
        break;
      }
    }
    console.log(ans);
}

main();
