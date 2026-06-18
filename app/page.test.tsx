import { render, screen } from '@testing-library/react'
import LandingPage from './page'

describe('LandingPage', () => {
  it('renders_hero_and_highlights', () => {
    render(<LandingPage />)
    expect(screen.getByRole('heading', { name: /video max/i })).toBeInTheDocument()
    expect(screen.getByText(/upload videos/i)).toBeInTheDocument()
    expect(screen.getByText(/auto transcription/i)).toBeInTheDocument()
    expect(screen.getByText(/organize & search/i)).toBeInTheDocument()
  })

  it('renders_platform_name_on_page', () => {
    render(<LandingPage />)
    expect(screen.getByText('Video Max')).toBeInTheDocument()
  })
})
