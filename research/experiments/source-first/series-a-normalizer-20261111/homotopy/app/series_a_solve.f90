!> All solutions of (III) of exact degree d,
!>     3 (K^2 - K - r) = 2 U (r U - r)',  U(0) = K(0) = 1,  deg U = deg K = d.
!> The coefficient equations (src/generated/series_a_terms.f90, derived with
!> fortsym) are solved by monodromy in the family with independent generic
!> coefficients on the same monomials, whose generic solution count is the
!> mixed volume, and then by one parameter homotopy to the true coefficients.
!> usage: series_a_solve d seed outfile [target_count]
!> Output: one line per solution, real and imaginary parts of u_1..u_d,
!> k_1..k_d, then the last relative Newton correction.
program series_a_solve
    use, intrinsic :: iso_fortran_env, only: dp => real64, int64, output_unit
    use fortnum_homotopy, only: poly_system_t, homotopy_options_t, &
        homotopy_stats_t, poly_system_init, poly_system_add_term, &
        poly_system_finalize, homotopy_plant, homotopy_monodromy, homotopy_move
    use fortnum_status, only: fortnum_status_t
    use series_a_terms, only: series_a_dmax, series_a_nterms, series_a_fill
    implicit none

    type(poly_system_t) :: sys
    type(homotopy_options_t) :: opts
    type(homotopy_stats_t) :: mstats, fstats
    type(fortnum_status_t) :: status
    integer, allocatable :: eq(:), nvar(:), v1(:), v2(:)
    integer(int64), allocatable :: cnum(:), cden(:)
    complex(dp), allocatable :: c0(:), ctarget(:), x0(:), sols(:, :), out(:, :)
    real(dp), allocatable :: acc(:)
    logical, allocatable :: ok(:)
    character(len=1024) :: arg, outfile
    integer :: d, seed, nt, t, nsol, unit, i, j, target_count
    integer(int64) :: tick0, tick1, rate

    call get_command_argument(1, arg)
    read (arg, *) d
    call get_command_argument(2, arg)
    read (arg, *) seed
    call get_command_argument(3, outfile)
    if (d < 1 .or. d > series_a_dmax) error stop 'degree outside the generated range'
    target_count = 2*catalan(d - 1)
    if (command_argument_count() >= 4) then
        call get_command_argument(4, arg)
        read (arg, *) target_count
    end if

    nt = series_a_nterms(d)
    allocate (eq(nt), nvar(nt), v1(nt), v2(nt), cnum(nt), cden(nt))
    call series_a_fill(d, eq, nvar, v1, v2, cnum, cden)
    call poly_system_init(sys, 2*d)
    allocate (ctarget(nt))
    do t = 1, nt
        select case (nvar(t))
        case (0)
            call poly_system_add_term(sys, eq(t), [integer ::], t)
        case (1)
            call poly_system_add_term(sys, eq(t), [v1(t)], t)
        case default
            call poly_system_add_term(sys, eq(t), [v1(t), v2(t)], t)
        end select
        ctarget(t) = cmplx(real(cnum(t), dp)/real(cden(t), dp), 0.0_dp, dp)
    end do
    call poly_system_finalize(sys)

    ! The generic count (mixed volume) is known, so monodromy runs until it is
    ! reached rather than stopping after loops without new solutions.
    opts%target = target_count
    opts%stagnant_loops = huge(1)
    opts%max_loops = 1000
    opts%seed = seed
    opts%verbosity = 1
    allocate (x0(2*d), c0(nt))
    call system_clock(tick0, rate)
    call homotopy_plant(sys, x0, c0, seed)
    call homotopy_monodromy(sys, x0, c0, opts, sols, nsol, status, mstats)
    write (output_unit, '(a,i0,a,i0,a,i0)') 'd = ', d, ': monodromy found ', nsol, &
        ' solutions over generic coefficients; expected ', target_count
    write (output_unit, '(a,i0,a,i0,a,i0,a,i0)') 'monodromy: loops ', mstats%loops, &
        ', segment tracks ', mstats%tracks, ', failed ', mstats%failed, &
        ', jumps ', mstats%jumps
    allocate (out(2*d, nsol), ok(nsol), acc(nsol))
    call homotopy_move(sys, sols, nsol, c0, ctarget, opts, out, ok, acc, fstats)
    call system_clock(tick1)
    write (output_unit, '(a,i0,a,i0,a,f0.1,a)') 'd = ', d, ': ', count(ok), &
        ' paths reached the coefficients of (III); wall ', &
        real(tick1 - tick0, dp)/real(rate, dp), ' s'
    write (output_unit, '(a,i0,a,i0)') 'final homotopy: failed ', fstats%failed, &
        ', coinciding endpoints left ', fstats%jumps

    if (count(.not. ok(1:nsol)) > 0) then
        ! Failed paths: the start point over the generic coefficients, then the
        ! last point reached on the way to the coefficients of (III).
        open (newunit=unit, file=trim(outfile)//'.failed', status='replace', action='write')
        do i = 1, nsol
            if (ok(i)) cycle
            write (unit, '(*(es26.17e3))') (real(sols(j, i)), aimag(sols(j, i)), j=1, 2*d), &
                (real(out(j, i)), aimag(out(j, i)), j=1, 2*d)
        end do
        close (unit)
    end if
    open (newunit=unit, file=trim(outfile), status='replace', action='write')
    do i = 1, nsol
        if (.not. ok(i)) cycle
        write (unit, '(*(es26.17e3))') (real(out(j, i)), aimag(out(j, i)), j=1, 2*d), acc(i)
    end do
    close (unit)
    if (count(ok) /= target_count .or. fstats%jumps > 0) &
        error stop 'incomplete: failed paths or coinciding endpoints'

contains

    pure integer function catalan(n) result(c)
        integer, intent(in) :: n
        integer(int64) :: b
        integer :: i
        b = 1
        do i = 1, n
            b = b*(n + i)/i
        end do
        c = int(b/(n + 1))
    end function catalan
end program series_a_solve
