import './App.css'

function App() {
  return (
    <div className="app">
      {/* Navbar */}
      <nav className="navbar">
        <div className="logo">
          <span className="logo-icon">🌱</span>
          <span>SahayakAI</span>
        </div>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#features">Features</a>
          <a href="#how-it-works">How It Works</a>
          <button className="nav-button">Get Started</button>
        </div>
      </nav>

      {/* Hero Section */}
      <main id="home">
        <section className="hero-section">
          <div className="hero-content">
            <span className="badge">AI-Powered Assistance</span>

            <h1>
              Your Smart
              <span className="highlight"> Digital Sahayak</span>
            </h1>

            <p className="hero-text">
              SahayakAI is an intelligent assistant designed to make everyday
              tasks easier, faster, and more accessible with the power of AI.
            </p>

            <div className="hero-buttons">
              <button className="primary-button">
                Get Started →
              </button>

              <button className="secondary-button">
                Learn More
              </button>
            </div>
          </div>

          <div className="hero-card">
            <div className="card-header">
              <span className="status-dot"></span>
              SahayakAI Assistant
            </div>

            <div className="chat-area">
              <div className="message assistant">
                👋 Hello! I'm SahayakAI.
              </div>

              <div className="message user">
                How can you help me?
              </div>

              <div className="message assistant">
                I can help you find information, solve problems, and guide you
                through your tasks.
              </div>
            </div>

            <div className="chat-input">
              <span>Ask SahayakAI anything...</span>
              <button>➤</button>
            </div>
          </div>
        </section>

        {/* Features */}
        <section id="features" className="features-section">
          <div className="section-heading">
            <span className="small-title">WHAT WE OFFER</span>
            <h2>Everything You Need, In One Place</h2>
            <p>
              SahayakAI brings intelligent assistance together in a simple and
              user-friendly experience.
            </p>
          </div>

          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">🤖</div>
              <h3>AI Assistance</h3>
              <p>
                Get intelligent responses and helpful guidance whenever you
                need it.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">⚡</div>
              <h3>Fast & Simple</h3>
              <p>
                Complete tasks quickly through an easy-to-use and intuitive
                interface.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">🔒</div>
              <h3>Secure</h3>
              <p>
                Designed with privacy and security in mind while handling your
                information.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">🌍</div>
              <h3>Accessible</h3>
              <p>
                A digital assistant designed to be useful and accessible to
                everyone.
              </p>
            </div>
          </div>
        </section>

        {/* How It Works */}
        <section id="how-it-works" className="steps-section">
          <div className="section-heading">
            <span className="small-title">HOW IT WORKS</span>
            <h2>Get Help in Three Simple Steps</h2>
          </div>

          <div className="steps">
            <div className="step">
              <div className="step-number">01</div>
              <h3>Ask</h3>
              <p>Tell SahayakAI what you need help with.</p>
            </div>

            <div className="step">
              <div className="step-number">02</div>
              <h3>Understand</h3>
              <p>Our AI processes your request and understands your needs.</p>
            </div>

            <div className="step">
              <div className="step-number">03</div>
              <h3>Assist</h3>
              <p>Receive a useful response and guidance instantly.</p>
            </div>
          </div>
        </section>

        {/* CTA */}
        <section className="cta-section">
          <div>
            <h2>Ready to get started?</h2>
            <p>
              Let SahayakAI be your intelligent digital companion.
            </p>
          </div>

          <button className="primary-button">
            Try SahayakAI →
          </button>
        </section>
      </main>

      {/* Footer */}
      <footer className="footer">
        <div className="logo">
          <span className="logo-icon">🌱</span>
          <span>SahayakAI</span>
        </div>

        <p>© 2026 SahayakAI. Built with AI for a better tomorrow.</p>
      </footer>
    </div>
  )
}

export default App