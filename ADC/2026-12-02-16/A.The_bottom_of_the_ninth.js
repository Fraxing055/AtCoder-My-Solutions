const fs = require('fs');

function main() {
    const tokens = fs.readFileSync(0, 'utf-8').trim().split(/\s+/);
    if (tokens[0] === '') return;

    let ptr = 0;
    const next = () => tokens[ptr++];
    const nextInt = () => Number(tokens[ptr++]);
    const nextBig = () => BigInt(tokens[ptr++]);

    // START

    let A = 0;
    let B = 0;
    
    for (let i=0; i<9; ++i) {
      A += nextInt();
    }
    for (let i=0; i<8; ++i) {
      B += nextInt();
    }
    let ans = (A - B) >= 0 ? A - B + 1 : 0

    console.log(ans);
}

main();
