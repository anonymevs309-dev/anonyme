// Simple Matrix effect for background
const canvas = document.getElementById('matrix-canvas');
if (canvas) {
  const ctx = canvas.getContext('2d');
  let width = canvas.width = window.innerWidth;
  let height = canvas.height = window.innerHeight;
  const cols = Math.floor(width / 20) + 1;
  const ypos = Array(cols).fill(0);

  function matrixTick() {
    ctx.fillStyle = 'rgba(0,0,0,0.04)';
    ctx.fillRect(0,0,width,height);
    ctx.fillStyle = '#00ff41';
    ctx.font = '14px Share Tech Mono';
    for (let i = 0; i < ypos.length; i++) {
      const text = String.fromCharCode(0x30A0 + Math.random()*96);
      const x = i * 20;
      ctx.fillText(text, x, ypos[i]*20);
      if (ypos[i]*20 > height && Math.random() > 0.975) ypos[i] = 0;
      ypos[i]++;
    }
  }
  setInterval(matrixTick, 75);
  window.addEventListener('resize', ()=>{width = canvas.width = window.innerWidth; height = canvas.height = window.innerHeight});
}
