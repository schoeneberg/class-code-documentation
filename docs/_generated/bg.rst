

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Most useful functions
^^^^^^^^^^^^^^^^^^^^^


.. py:function:: get_background

   Return a dictionary of background quantities at all times.
   The name and list of quantities in the returned dictionary are
   defined in CLASS, in background_output_titles() and
   background_output_data(). The keys of the dictionary refer to
   redshift 'z', proper time 'proper time [Gyr]', conformal time
   'conf. time [Mpc]', and many quantities such as the Hubble
   rate, distances, densities, pressures, or growth factors. For
   each key, the dictionary contains an array of values
   corresponding to each sampled value of time.

   This function works for whatever request in the 'output'
   field, and even if 'output' was not passed or left blank.


.. py:function:: Hubble(z)

   Return the Hubble rate H(z) - more precisely, the inverse Hubble radius H(z)/c (units 1/Mpc).
   The user can pass a single z or an array of z. The shape of the output z is set accordingly.

   :param z: Redshift single value or array)

.. py:function:: comoving_distance(z)

   Return the comoving distance (units of Mpc) at redshift z.
   If the user passes a single value of z, the function returns comoving_distance(z).
   If the user passes an array of z values, the function sets the shape of comoving_distance(z) accordingly.

   :param z: Redshift (single value or array)

.. py:function:: luminosity_distance(z)

   Return the luminosity distance d_L(z) in units of Mpc.
   The function accepts single entries or arrays of z values.

   :param z: Redshift

.. py:function:: angular_distance(z)

   Return the angular diameter distance (units of Mpc) at redshift z.
   If the user passes a single value of z, the function returns angular_distance(z).
   If the user passes an array of z values, the function sets the shape of angular_distance(z) accordingly.

   :param z: Redshift (single value or array)

.. py:function:: angular_distance_from_to(z1 , z2)

   Return the angular diameter distance (units of Mpc) of object
   at z2 as seen by observer at z1, that is,
   sin_K((chi2-chi1)*np.sqrt(|k|))/np.sqrt(|k|)/(1+z2).  If
   z1>z2, returns zero.

   :param z1: Observer redshift
   :param z2: Source redshift
density
^^^^^^^


.. py:function:: Om_m(z)

   Return the fractional density Omega(z) of total matter at redshift z (dimensionless).
   The user can pass a single z or an array of z. The shape of the output is set accordingly.

   :param z: Redshift single value or array)

.. py:function:: Om_b(z)

   Return the fractional density Omega(z) of baryons at redshift z (dimensionless).
   The user can pass a single z or an array of z. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)

.. py:function:: Om_cdm(z)

   Return the fractional density Omega(z) of CDM at redshift z (dimensionless).
   The user can pass a single z or an array of z. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)

.. py:function:: Om_ncdm(z)

   Return the fractional density Omega(z) of non-cold dark matter at redshift z (dimensionless).
   The user can pass a single z or an array of z. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)
Other functions
^^^^^^^^^^^^^^^


.. py:function:: z_of_r(z)

   Return the comoving radius r(z) (in units of Mpc) of an object
   seen at redshift z (dimensionless), as well and the derivative
   dz/dr (in units of 1/Mpc). The name of the function is
   misleading, it should be r_of_z. This naming inconsistency
   propagated until now and could be fixed at some point. The
   function accepts single entries or arrays of z values.

   :param z: Redshift
   :returns float array: Comoving radius
   :returns real array: Derivative dz/dr

.. py:function:: z_of_tau(tau)

   Return the redshift z (units of Mpc) corresponding to a given conformal time tau (units of Mpc).
   The user can pass a single tau or an array of tau. The shape of the output z is set accordingly.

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

