import { render, screen } from '@testing-library/react'
import HeroSection from './HeroSection'

describe('HeroSection', () => {
  it('renders_platform_name', () => {
    render(<HeroSection />)
    expect(screen.getByRole('heading', { name: 'Video Max' })).toBeInTheDocument()
  })

  it('renders_both_cta_links', () => {
    render(<HeroSection />)
    expect(screen.getByRole('link', { name: /sign up/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /log in/i })).toBeInTheDocument()
  })

  it('sign_up_href_is_register', () => {
    render(<HeroSection />)
    expect(screen.getByRole('link', { name: /sign up/i })).toHaveAttribute('href', '/register')
  })

  it('login_href_is_login', () => {
    render(<HeroSection />)
    expect(screen.getByRole('link', { name: /log in/i })).toHaveAttribute('href', '/login')
  })
})
