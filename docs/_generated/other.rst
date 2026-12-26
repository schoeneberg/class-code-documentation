

.. note::

  The following part is automatically parsed from ``python/classy/classy.py``.
  We would appreciate if you report any bugs/incorrect parses to the developers.

Other functions
^^^^^^^^^^^^^^^


.. py:function:: which_wrapper

   Print a message identifying which wrapper this classy is built on.

.. py:function:: spectral_distortion_amplitudes

   Return the spectral distortion amplitude for each distorsion
   type g, mu, y, and residuals. The number of outputs beyond (g,
   mu, y) is the number of PCA components requested by the user
   using the input parameteer 'sd_PCA_size'

   This function requires that the 'ouput' field contains at least 'Sd'.


.. py:function:: spectral_distortion

   Return the shape of the total spectral distortion (units of
   10^26 W m^-2 Hz^-1 sr^-1) as a function of frequency (units of
   GHz).

   This function requires that the 'ouput' field contains at least 'Sd'.

   :returns: Tuple ``(sd_nu, sd_amp)`` containing

      - **sd_nu**: Array of frequencies nu/[1 GHz] (units of GHz)
      - **sd_amp**: Array of total spectral distortion at these frequencies (units of 10^26 W m^-2 Hz^-1 sr^-1)
