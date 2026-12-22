

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Most useful functions
^^^^^^^^^^^^^^^^^^^^^


.. py:function:: get_background

   Return a dictionary of background quantities, each an array
   over all sampled times.

   The keys of the dictionary refer to
   redshift ``z``, proper time ``proper time [Gyr]``, conformal time
   ``conf. time [Mpc]``, and many quantities such as the Hubble
   rate, distances, densities, pressures, or growth factors. For
   each key, the dictionary contains an array of values
   corresponding to each sampled values of time.

   This function works for whatever request in the ``output``
   field, and even if ``output`` was not passed or left blank.

   .. hint :: 
     The name and list of quantities in the returned dictionary are
     defined in CLASS, in ``background_output_titles()`` and
     ``background_output_data()``. 


.. py:function:: Hubble(z)

   Return the Hubble rate :math:`H(z)` - more precisely, the inverse Hubble radius :math:`H(z)/c` (units 1/Mpc) as a function of redshift :math:`z`. To convert to :math:`1/m` or :math:`1/s` physical SI units, see the conversion factors :py:attr:`Mpc_to_m` and :py:attr:`c`.
   The user can pass a single ``z`` or an array of ``z``. The shape of the output is set accordingly.

   :param z: Redshift single value or array)

.. py:function:: comoving_distance(z)

   Return the comoving distance :math:`D_M(z)` (units of Mpc) at redshift :math:`z`.
   The input can be a single value or an array, and the output is returned correspondingly.

   :param z: Redshift (single value or array)

.. py:function:: luminosity_distance(z)

   Return the luminosity distance :math:`D_L(z)` (units of Mpc) at redshift :math:`z`.
   The input can be a single value or an array, and the output is returned correspondingly.

   :param z: Redshift (single value or array)

.. py:function:: angular_distance(z)

   Return the angular diameter distance :math:`D_A(z)` (units of Mpc) at redshift :math:`z`.
   The input can be a single value or an array, and the output is returned correspondingly.

   :param z: Redshift (single value or array)

.. py:function:: angular_distance_from_to(z1 , z2)

   Return the angular diameter distance :math:`D_A(z_1, z_2)` (units of Mpc) of object
   at z2 as seen by observer at z1, that is,
   :math:`\sin_K(D_c(z_2)-D_c(z_1))/(1+z_2)` with comoving
   coordinate distance :math:`D_c(z)` also often denoted as :math:`\chi`.

   .. hint :: 
     If :math:`z_1>z_2` , returns zero.

   :param z1: Observer redshift
   :param z2: Source redshift
Density Utilities
^^^^^^^^^^^^^^^^^


.. py:function:: Om_m(z)

   Return the fractional density :math:`\Omega_\mathrm{m}(z) = \rho_\mathrm{m}(z)/\rho_\mathrm{crit}(z)` of total matter at redshift :math:`z` (dimensionless).
   The user can pass a single ``z`` or an array of ``z``. The shape of the output is set accordingly.

   :param z: Redshift single value or array)

.. py:function:: Om_b(z)

   Return the fractional density :math:`\Omega_\mathrm{b}(z) = \rho_\mathrm{b}(z)/\rho_\mathrm{crit}(z)` of baryons at redshift :math:`z` (dimensionless).
   The user can pass a single ``z`` or an array of ``z``. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)

.. py:function:: Om_cdm(z)

   Return the fractional density :math:`\Omega_\mathrm{cdm}(z) = \rho_\mathrm{cdm}(z)/\rho_\mathrm{crit}(z)` of CDM at redshift :math:`z` (dimensionless).
   The user can pass a single ``z`` or an array of ``z``. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)

.. py:function:: Om_ncdm(z)

   Return the fractional density :math:`\Omega_\nu(z) = \rho_\nu(z)/\rho_\mathrm{crit}(z)` of non-cold dark matter at redshift :math:`z` (dimensionless).
   The user can pass a single ``z`` or an array of ``z``. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)
Other functions
^^^^^^^^^^^^^^^


.. py:function:: z_of_r(z)

   Return the comoving distance :math:`D_M(z)` (in units of Mpc) 
   of an object seen at redshift :math:`z` (dimensionless),
   as well and the derivative
   :math:`dz/dr = H(z)` (in units of 1/Mpc). 

   .. hint:: 
     The name of the function is misleading, it should be r_of_z.
     This naming inconsistency propagated until now and could be 
     fixed at some point, so using :py:attr:`Hubble` and 
     :py:attr:`comoving_distance` is preferred

   The function accepts single entries or arrays of z values.

   :param z: Redshift
   :returns: Tuple ``(r, H)`` containing

      - **r**: Comoving radius
      - **H**: Derivative dz/dr

.. py:function:: z_of_tau(tau)

   Return the redshift :math:`z` (dimensionless) corresponding to a given conformal time :math:`\tau` (units of Mpc).
   The user can pass a single ``tau`` or an array of ``tau``. The shape of the output z is set accordingly.

   :param tau: Conformal time (single value or array)
Deprecated
^^^^^^^^^^
.. warning::
  These functions should never be used, they are deprecated an will be removed in future releases




.. py:function:: Omega0_m

   Return the fractional density Omega (dimensionless) of total
   non-relativistic matter (baryons, dark matter, massive
   neutrinos...) evaluated today. Strictly identical to the
   previously defined property Omega_m, but we leave it not to
   break compatibility.


.. py:function:: Omega0_k

   Return the effective fractional density Omega (dimensionless) of curvature evaluated today.
   Strictly identical to the previously defined
   property Omega_k, but we leave it not to break
   compatibility.


.. py:function:: Omega0_cdm

   Return the fractional density Omega (dimensionless) of CDM
   evaluated today. Strictly identical to the previously defined
   property Omega_cdm, but we leave it not to break
   compatibility.

