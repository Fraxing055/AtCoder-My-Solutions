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
    let lst = [];
    
    for (let i=0; i<N; ++i) {
      let cal = 0;
      for (let j=0; j<7; ++j) {
        cal += nextInt();
      }
      lst.push(cal);
    }
    
    console.log(...lst);
}

main();
