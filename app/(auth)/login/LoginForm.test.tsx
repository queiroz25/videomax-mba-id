import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { useRouter } from 'next/navigation'
import LoginForm from './LoginForm'
import { apiFetch, ApiError } from '@/lib/api'

jest.mock('next/navigation', () => ({
  useRouter: jest.fn(),
}))

jest.mock('@/lib/api', () => ({
  apiFetch: jest.fn(),
  ApiError: class ApiError extends Error {
    constructor(public code: string, message: string, public status: number) {
      super(message)
    }
  },
}))

const mockPush = jest.fn()

beforeEach(() => {
  jest.clearAllMocks()
  ;(useRouter as jest.Mock).mockReturnValue({ push: mockPush })
})

describe('LoginForm', () => {
  it('renders_email_password_and_forgot_link', () => {
    render(<LoginForm />)
    expect(screen.getByRole('textbox', { name: /email/i })).toBeInTheDocument()
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /forgot password/i })).toBeInTheDocument()
  })

  it('shows_error_on_wrong_credentials', async () => {
    ;(apiFetch as jest.Mock).mockRejectedValue(
      new ApiError('AUTH003', 'Incorrect email or password.', 401)
    )
    render(<LoginForm />)
    fireEvent.change(screen.getByRole('textbox', { name: /email/i }), {
      target: { value: 'user@example.com' },
    })
    fireEvent.change(screen.getByLabelText(/password/i), {
      target: { value: 'WrongPass1' },
    })
    fireEvent.click(screen.getByRole('button', { name: /log in/i }))
    await waitFor(() => {
      expect(screen.getByText('Incorrect email or password.')).toBeInTheDocument()
    })
  })

  it('redirects_to_library_on_success', async () => {
    ;(apiFetch as jest.Mock).mockResolvedValue({ message: 'Logged in successfully' })
    render(<LoginForm />)
    fireEvent.change(screen.getByRole('textbox', { name: /email/i }), {
      target: { value: 'user@example.com' },
    })
    fireEvent.change(screen.getByLabelText(/password/i), {
      target: { value: 'ValidPass1' },
    })
    fireEvent.click(screen.getByRole('button', { name: /log in/i }))
    await waitFor(() => {
      expect(mockPush).toHaveBeenCalledWith('/library')
    })
  })
})
