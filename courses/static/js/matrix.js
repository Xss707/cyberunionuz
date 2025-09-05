// Matrix background effect
document.addEventListener('DOMContentLoaded', function() {
    const canvas = document.getElementById('matrix');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    
    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    
    window.addEventListener('resize', resize);
    resize();
    
    const chars = 'アカサタナハマヤラワ0123456789+=<>[]{}#$%&_';
    const fontSize = 14;
    let columns = Math.floor(canvas.width / fontSize);
    let drops = Array(columns).fill(1);
    
    function draw() {
        ctx.fillStyle = 'rgba(10,15,13,0.07)';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        ctx.fillStyle = '#22ff88';
        ctx.font = fontSize + 'px monospace';
        
        for (let i = 0; i < drops.length; i++) {
            const text = chars[Math.floor(Math.random() * chars.length)];
            ctx.fillText(text, i * fontSize, drops[i] * fontSize);
            
            if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
                drops[i] = 0;
            }
            drops[i]++;
        }
        
        requestAnimationFrame(draw);
    }
    
    draw();
});

// Typing effect
document.addEventListener('DOMContentLoaded', function() {
    const typing = document.getElementById('typing');
    if (!typing) return;
    
    const messages = [
        'real lab + report shablonlari',
        'OWASP Top 10ni amalda',
        'HackerOne / Bugcrowd tajribasi'
    ];
    
    let mi = 0, ci = 0, deleting = false;
    
    function type() {
        const m = messages[mi];
        typing.textContent = m.slice(0, ci);
        
        if (!deleting) {
            ci++;
            if (ci > m.length + 8) {
                deleting = true;
            }
        } else {
            ci--;
            if (ci === 0) {
                deleting = false;
                mi = (mi + 1) % messages.length;
            }
        }
        
        setTimeout(type, deleting ? 40 : 70);
    }
    
    type();
});

// Countdown timer
document.addEventListener('DOMContentLoaded', function() {
    const countdownEl = document.getElementById('countdown');
    if (!countdownEl) return;
    
    const deadline = new Date();
    deadline.setDate(deadline.getDate() + 5);
    deadline.setHours(23, 59, 59, 0);
    
    function tick() {
        const now = new Date();
        const diff = deadline - now;
        
        if (diff <= 0) {
            countdownEl.textContent = 'yakunlandi';
            return;
        }
        
        const d = Math.floor(diff / 86400000);
        const h = Math.floor((diff % 86400000) / 3600000);
        const m = Math.floor((diff % 3600000) / 60000);
        const s = Math.floor((diff % 60000) / 1000);
        
        countdownEl.textContent = `${d} kun ${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
        setTimeout(tick, 1000);
    }
    
    tick();
});