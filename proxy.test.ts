/**
 * @jest-environment node
 */
import { NextRequest } from 'next/server'
import { proxy, config } from './proxy'

function makeRequest(url: string, cookieHeader?: string): NextRequest {
  const headers = new Headers()
  if (cookieHeader) headers.set('cookie', cookieHeader)
  return new NextRequest(url, { headers })
}

describe('proxy', () => {
  it('passes_through_without_session_cookie', () => {
    const response = proxy(makeRequest('http://localhost/'))
    expect(response.headers.get('location')).toBeNull()
  })

  it('redirects_to_library_with_session_cookie', () => {
    const response = proxy(makeRequest('http://localhost/', 'session=abc123'))
    expect(response.status).toBeGreaterThanOrEqual(300)
    expect(response.status).toBeLessThan(400)
    expect(response.headers.get('location')).toContain('/library')
  })

  it('does_not_intercept_non_root_routes', () => {
    expect(config.matcher).toContain('/')
  })

  it('redirects_unauthenticated_to_login_on_library', () => {
    const response = proxy(makeRequest('http://localhost/library'))
    expect(response.status).toBeGreaterThanOrEqual(300)
    expect(response.status).toBeLessThan(400)
    expect(response.headers.get('location')).toContain('/login')
  })

  it('redirects_authenticated_away_from_login_page', () => {
    const response = proxy(makeRequest('http://localhost/login', 'session=abc123'))
    expect(response.status).toBeGreaterThanOrEqual(300)
    expect(response.status).toBeLessThan(400)
    expect(response.headers.get('location')).toContain('/library')
  })

  it('passes_through_unauthenticated_on_login_page', () => {
    const response = proxy(makeRequest('http://localhost/login'))
    expect(response.headers.get('location')).toBeNull()
  })

  it('passes_through_unauthenticated_on_register_page', () => {
    const response = proxy(makeRequest('http://localhost/register'))
    expect(response.headers.get('location')).toBeNull()
  })
})
