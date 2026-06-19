import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

const PROTECTED_ROUTES = ['/library', '/upload', '/video', '/categories', '/tags']
const AUTH_ROUTES = ['/register', '/login', '/forgot-password', '/reset-password']

function isProtected(pathname: string): boolean {
  return PROTECTED_ROUTES.some(
    (r) => pathname === r || pathname.startsWith(r + '/')
  )
}

function isAuthRoute(pathname: string): boolean {
  return AUTH_ROUTES.some(
    (r) => pathname === r || pathname.startsWith(r + '/')
  )
}

export function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl
  const session = request.cookies.get('session')

  if (isProtected(pathname)) {
    if (!session) {
      return NextResponse.redirect(new URL('/login', request.url))
    }
    return NextResponse.next()
  }

  if (isAuthRoute(pathname) || pathname === '/') {
    if (session) {
      return NextResponse.redirect(new URL('/library', request.url))
    }
    return NextResponse.next()
  }

  return NextResponse.next()
}

export const config = {
  matcher: [
    '/',
    '/library/:path*',
    '/upload/:path*',
    '/video/:path*',
    '/categories/:path*',
    '/tags/:path*',
    '/register',
    '/login',
    '/forgot-password',
    '/reset-password',
  ],
}
