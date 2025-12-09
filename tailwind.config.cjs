// Configuración mínima de Tailwind
module.exports = {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      // Aquí definimos tokens navideños si lo deseas
      colors: {
        'navy-night': '#0F1724',
        'christmas-red': '#C62828',
        'pine-green': '#1B5E20',
        'gold': '#D4AF37'
      }
    }
  },
  plugins: []
}
