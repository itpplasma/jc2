!> The generated terms of (III) against the closed-form coefficient equations
!>     E_m = 3 (k_m + sum_{i=1}^{m-1} k_i k_{m-i} - [m = 1])
!>           - 2 sum_{j=1}^{m} (j + 1) u_j u_{m-j},      u_0 = 1,
!> evaluated at random complex points for every generated degree.
program test_series_a_terms
    use, intrinsic :: iso_fortran_env, only: dp => real64, int64
    use series_a_terms, only: series_a_dmax, series_a_nterms, series_a_fill
    implicit none

    integer :: d, trial, nfail
    real(dp) :: worst

    nfail = 0
    worst = 0.0_dp
    do d = 1, series_a_dmax
        do trial = 1, 5
            call compare(d, worst, nfail)
        end do
    end do
    print '(a,i0,a,es9.2)', 'test_series_a_terms: degrees 1..', series_a_dmax, &
        ', largest relative difference ', worst
    if (nfail /= 0) error stop 1

contains

    subroutine compare(d, worst, nfail)
        integer, intent(in) :: d
        real(dp), intent(inout) :: worst
        integer, intent(inout) :: nfail
        integer, allocatable :: eq(:), nvar(:), v1(:), v2(:)
        integer(int64), allocatable :: cnum(:), cden(:)
        complex(dp) :: x(2*d), u(0:2*d), k(0:2*d), gen(2*d), ref(2*d), term
        real(dp) :: re(2*d), im(2*d), scale
        integer :: nt, t, m, i, j

        nt = series_a_nterms(d)
        allocate (eq(nt), nvar(nt), v1(nt), v2(nt), cnum(nt), cden(nt))
        call series_a_fill(d, eq, nvar, v1, v2, cnum, cden)
        call random_number(re)
        call random_number(im)
        x = cmplx(2*re - 1, 2*im - 1, dp)
        gen = 0
        do t = 1, nt
            term = real(cnum(t), dp)/real(cden(t), dp)
            if (nvar(t) >= 1) term = term*x(v1(t))
            if (nvar(t) >= 2) term = term*x(v2(t))
            gen(eq(t)) = gen(eq(t)) + term
        end do
        u = 0
        k = 0
        u(0) = 1
        k(0) = 1
        u(1:d) = x(1:d)
        k(1:d) = x(d + 1:2*d)
        do m = 1, 2*d
            ref(m) = 3*k(m)
            do i = 1, m - 1
                ref(m) = ref(m) + 3*k(i)*k(m - i)
            end do
            if (m == 1) ref(m) = ref(m) - 3
            do j = 1, m
                ref(m) = ref(m) - 2*(j + 1)*u(j)*u(m - j)
            end do
        end do
        scale = max(1.0_dp, maxval(abs(ref)))
        worst = max(worst, maxval(abs(gen - ref))/scale)
        if (maxval(abs(gen - ref)) > 1.0e-12_dp*scale) then
            print '(a,i0)', 'mismatch for degree ', d
            nfail = nfail + 1
        end if
    end subroutine compare
end program test_series_a_terms
