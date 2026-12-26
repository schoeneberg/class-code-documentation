

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Most useful functions
^^^^^^^^^^^^^^^^^^^^^


.. py:function:: get_thermodynamics

   Return a dictionary of thermodynbamics quantities evaluated
   at all sampled times. The keys of the dictionary
   refer to the scale factor ``scale factor a``, redshift ``z``,
   conformal time ``conf. time [Mpc]``, and many quantities such as
   the electron ionization fraction :math:`x_e(z)` as ``x_e``, 
   scattering rates :math:`\kappa'(z)` as ``kappa' [Mpc^-1]``,
   temperatures, visibility functions, etc.
   For each key, the dictionary contains an
   array of values corresponding to each sampled value of time.

   This function works for whatever request in the ``output``
   field, and even if ``output`` was not passed or left blank.

   .. hint :: 
     The name and list of quantities in the returned
     dictionary are defined in CLASS, in
     ``thermodynamics_output_titles()`` and
     ``thermodynamics_output_data()``.

Other functions
^^^^^^^^^^^^^^^


.. py:function:: ionization_fraction(z)

   Return the electron ionization fraction x_e (dimensionless)
   for a given redshift z. CLASS sticks to the standard
   definition x_e = n_free_electrons / n_H, such that x_e can be
   bigger than one due to Helium.
   The user can pass a single z or an array of z. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)

.. py:function:: baryon_temperature(z)

   Return the baryon temperature T_b (units of K) for a given redshift z.
   The user can pass a single z or an array of z. The shape of the output is set accordingly.

   :param z: Redshift (single value or array)
