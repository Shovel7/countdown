<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Coast Electric Countdown</title>
  <style>
    body {
      background-color: #1a1a1a;
      color: #00bfff;
      font-family: 'Orbitron', sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }

    .timer-container {
      background: #2b2b2b;
      border: 2px solid #00bfff;
      border-radius: 20px;
      padding: 40px;
      box-shadow: 0 0 20px #00bfff55;
      text-align: center;
      width: 400px;
    }

    .title {
      font-size: 1.2em;
      margin-bottom: 20px;
    }

    .countdown {
      font-size: 3em;
      letter-spacing: 0.1em;
      margin-bottom: 20px;
    }

    .footer {
      font-size: 1em;
      opacity: 0.7;
      margin-top: 10px;
    }
  </style>
</head>
<body>
  <div class="timer-container">
    <div class="title">POWER WILL COME BACK ON IN</div>
    <div id="countdown" class="countdown">--:--:--</div>
    <div class="footer">COAST ELECTRIC POWER ASSOCIATION</div>
  </div>

  <script>
    // Set a random countdown between 30 minutes and 2 hours
    const minutes = Math.floor(Math.random() * (120 - 30 + 1)) + 30;
    const targetTime = new Date(new Date().getTime() + minutes * 60000);

    function updateCountdown() {
      const now = new Date();
      const distance = targetTime - now;

      if (distance <= 0) {
        document.getElementById("countdown").innerHTML = "00:00:00";
        clearInterval(timer);
        return;
      }

      const hrs = String(Math.floor((distance / (1000 * 60 * 60)) % 24)).padStart(2, '0');
      const mins = String(Math.floor((distance / (1000 * 60)) % 60)).padStart(2, '0');
      const secs = String(Math.floor((distance / 1000) % 60)).padStart(2, '0');

      document.getElementById("countdown").innerHTML = `${hrs}:${mins}:${secs}`;
    }

    updateCountdown();
    const timer = setInterval(updateCountdown, 1000);
  </script>
</body>
</html>
