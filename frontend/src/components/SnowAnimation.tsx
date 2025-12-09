import './SnowAnimation.css'

export default function SnowAnimation() {
  // Generate multiple snowflakes
  const snowflakes = Array.from({ length: 50 }, (_, i) => i)

  return (
    <div className="snow-container">
      {snowflakes.map((flake) => (
        <div
          key={flake}
          className="snowflake"
          style={{
            left: `${Math.random() * 100}%`,
            animationDelay: `${Math.random() * 5}s`,
            animationDuration: `${5 + Math.random() * 10}s`,
            opacity: 0.3 + Math.random() * 0.7,
          }}
        >
          ❄
        </div>
      ))}
    </div>
  )
}

