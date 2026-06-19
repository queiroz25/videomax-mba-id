import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { useRouter } from 'next/navigation'
import RegisterForm from './RegisterForm'
import { apiFetch } from '@/lib/api'
import { ApiError } from '@/lib/api'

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

describe('RegisterForm', () => {
  it('renders_email_and_password_fields', () => {
    render(<RegisterForm />)
    expect(screen.getByRole('textbox', { name: /email/i })).toBeInTheDocument()
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument()
  })

  it('shows_error_on_duplicate_email', async () => {
    ;(apiFetch as jest.Mock).mockRejectedValue(
      new ApiError('AUTH001', 'This email is already in use.', 409)
    )
    render(<RegisterForm />)
    fireEvent.change(screen.getByRole('textbox', { name: /email/i }), {
      target: { value: 'dup@example.com' },
    })
    fireEvent.change(screen.getByLabelText(/password/i), {
      target: { value: 'ValidPass1' },
    })
    fireEvent.click(screen.getByRole('button', { name: /sign up/i }))
    await waitFor(() => {
      expect(
        screen.getByText('This email is already in use.')
      ).toBeInTheDocument()
    })
  })

  it('shows_error_on_invalid_password', async () => {
    ;(apiFetch as jest.Mock).mockRejectedValue(
      new ApiError(
        'UNKNOWN',
        'Password must be at least 8 characters and include uppercase, lowercase, and a number.',
        422
      )
    )
    render(<RegisterForm />)
    fireEvent.change(screen.getByRole('textbox', { name: /email/i }), {
      target: { value: 'a@example.com' },
    })
    fireEvent.change(screen.getByLabelText(/password/i), {
      target: { value: 'weak' },
    })
    fireEvent.click(screen.getByRole('button', { name: /sign up/i }))
    await waitFor(() => {
      expect(
        screen.getByText(
          'Password must be at least 8 characters and include uppercase, lowercase, and a number.'
        )
      ).toBeInTheDocument()
    })
  })

  it('redirects_to_library_on_success', async () => {
    ;(apiFetch as jest.Mock).mockResolvedValue({ message: 'Account created successfully' })
    render(<RegisterForm />)
    fireEvent.change(screen.getByRole('textbox', { name: /email/i }), {
      target: { value: 'new@example.com' },
    })
    fireEvent.change(screen.getByLabelText(/password/i), {
      target: { value: 'ValidPass1' },
    })
    fireEvent.click(screen.getByRole('button', { name: /sign up/i }))
    await waitFor(() => {
      expect(mockPush).toHaveBeenCalledWith('/library')
    })
  })
})
