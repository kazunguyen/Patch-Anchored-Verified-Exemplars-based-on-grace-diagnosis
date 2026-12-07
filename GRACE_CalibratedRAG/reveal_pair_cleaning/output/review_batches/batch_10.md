# ReVeal Stage 1 Candidates — Batch 10/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_7478_15649
- **IDs**: `reveal:train:7478` -> `reveal:train:15649` | **func**: `vp9_iht8x8_64_add_c` | **project**: `chrome` | **sim**: 0.9785 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_iht8x8_64_add_c ( const int16_t * input , uint8_t * dest , int stride , int tx_type )`
- **after_sig**: `void vp9_iht8x8_64_add_c ( const tran_low_t * input , uint8_t * dest , int stride , int tx_type )`
```diff
--- reveal:train:7478
+++ reveal:train:15649
@@ -1,10 +1,10 @@
-void vp9_iht8x8_64_add_c ( const int16_t * input , uint8_t * dest , int stride , int tx_type ) {
+void vp9_iht8x8_64_add_c ( const tran_low_t * input , uint8_t * dest , int stride , int tx_type ) {
  int i , j ;
- int16_t out [ 8 * 8 ] ;
- int16_t * outptr = out ;
- int16_t temp_in [ 8 ] , temp_out [ 8 ] ;
+ tran_low_t out [ 8 * 8 ] ;
+ tran_low_t * outptr = out ;
+ tran_low_t temp_in [ 8 ] , temp_out [ 8 ] ;
  const transform_2d ht = IHT_8 [ tx_type ] ;
  for ( i = 0 ;
  i < 8 ;
  ++ i ) {
  ht . rows ( input , outptr ) ;
```

## reveal_clean_7486_6700
- **IDs**: `reveal:train:7486` -> `reveal:train:6700` | **func**: `chal_reply_h` | **project**: `debian` | **sim**: 0.9791 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:7486
+++ reveal:train:6700
@@ -32,7 +32,10 @@
  logger ( LOG_DEBUG , "Expected challenge reply: %s" , hishash ) ;
  }
  return false ;
  }
  c -> allow_request = ACK ;
+ if ( ! c -> outgoing ) {
+ send_chal_reply ( c ) ;
+ }
  return send_ack ( c ) ;
  }
```

## reveal_clean_7487_980
- **IDs**: `reveal:train:7487` -> `reveal:train:980` | **func**: `ppc_prep_init` | **project**: `debian` | **sim**: 0.9962 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:7487
+++ reveal:train:980
@@ -38,16 +38,16 @@
  # if 1 nb_nics1 = nb_nics ;
  if ( nb_nics1 > NE2000_NB_MAX ) nb_nics1 = NE2000_NB_MAX ;
  for ( i = 0 ;
  i < nb_nics1 ;
  i ++ ) {
- ne2000_init ( ne2000_io [ i ] , ne2000_irq [ i ] , & nd_table [ i ] ) ;
+ isa_ne2000_init ( ne2000_io [ i ] , ne2000_irq [ i ] , & nd_table [ i ] ) ;
  }
  # endif for ( i = 0 ;
  i < 2 ;
  i ++ ) {
- ide_init ( ide_iobase [ i ] , ide_iobase2 [ i ] , ide_irq [ i ] , bs_table [ 2 * i ] , bs_table [ 2 * i + 1 ] ) ;
+ isa_ide_init ( ide_iobase [ i ] , ide_iobase2 [ i ] , ide_irq [ i ] , bs_table [ 2 * i ] , bs_table [ 2 * i + 1 ] ) ;
  }
  kbd_init ( ) ;
  AUD_init ( ) ;
  DMA_init ( ) ;
  fdctrl_init ( 6 , 2 , 0 , 0x3f0 , fd_table ) ;
```

## reveal_clean_7548_11647
- **IDs**: `reveal:train:7548` -> `reveal:train:11647` | **func**: `bluetooth_add_address` | **project**: `debian` | **sim**: 0.997 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:7548
+++ reveal:train:11647
@@ -26,11 +26,11 @@
  else {
  p_conv_data -> bta2dp_info = ( bta2dp_codec_info_t * ) wmem_memdup ( wmem_file_scope ( ) , data , sizeof ( bta2dp_codec_info_t ) ) ;
  p_conv_data -> btvdp_info = NULL ;
  }
  }
- rtp_free_hash_dyn_payload ( p_conv_data -> rtp_dyn_payload ) ;
+ rtp_dyn_payload_free ( p_conv_data -> rtp_dyn_payload ) ;
  g_strlcpy ( p_conv_data -> method , setup_method , MAX_RTP_SETUP_METHOD_SIZE + 1 ) ;
  p_conv_data -> frame_number = setup_frame_number ;
  p_conv_data -> is_video = is_video ;
  p_conv_data -> rtp_dyn_payload = NULL ;
  p_conv_data -> srtp_info = NULL ;
```

## reveal_clean_7594_3543
- **IDs**: `reveal:train:7594` -> `reveal:train:3543` | **func**: `_gcry_ecc_fill_in_curve` | **project**: `debian` | **sim**: 0.9893 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:7594
+++ reveal:train:3543
@@ -23,11 +23,11 @@
  }
  }
  else {
  for ( idx = 0 ;
  domain_parms [ idx ] . desc ;
- idx ++ ) if ( nbits == domain_parms [ idx ] . nbits ) break ;
+ idx ++ ) if ( nbits == domain_parms [ idx ] . nbits && domain_parms [ idx ] . model == MPI_EC_WEIERSTRASS ) break ;
  }
  if ( ! domain_parms [ idx ] . desc ) return GPG_ERR_UNKNOWN_CURVE ;
  if ( fips_mode ( ) && ! domain_parms [ idx ] . fips ) return GPG_ERR_NOT_SUPPORTED ;
  switch ( domain_parms [ idx ] . model ) {
  case MPI_EC_WEIERSTRASS : case MPI_EC_TWISTEDEDWARDS : break ;
```

## reveal_clean_7622_17982
- **IDs**: `reveal:train:7622` -> `reveal:train:17982` | **func**: `mode` | **project**: `debian` | **sim**: 0.9979 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (bounds_check)
```diff
--- reveal:train:7622
+++ reveal:train:17982
@@ -202,12 +202,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  gctx -> tls_aad_len = arg ;
  {
  unsigned int len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_GCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_GCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= EVP_GCM_TLS_TAG_LEN ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < EVP_GCM_TLS_TAG_LEN ) return 0 ;
+ len -= EVP_GCM_TLS_TAG_LEN ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return EVP_GCM_TLS_TAG_LEN ;
  case EVP_CTRL_COPY : {
```

## reveal_clean_7630_9731
- **IDs**: `reveal:train:7630` -> `reveal:train:9731` | **func**: `jbig2_decode_halftone_mmr` | **project**: `debian` | **sim**: 0.9895 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (integer_type)
```diff
--- reveal:train:7630
+++ reveal:train:9731
@@ -1,11 +1,11 @@
 int jbig2_decode_halftone_mmr ( Jbig2Ctx * ctx , const Jbig2GenericRegionParams * params , const byte * data , size_t size , Jbig2Image * image , size_t * consumed_bytes ) {
  Jbig2MmrCtx mmr ;
- const int rowstride = image -> stride ;
+ const uint32_t rowstride = image -> stride ;
  byte * dst = image -> data ;
  byte * ref = NULL ;
- int y ;
+ uint32_t y ;
  int code = 0 ;
  const uint32_t EOFB = 0x001001 ;
  jbig2_decode_mmr_init ( & mmr , image -> width , image -> height , data , size ) ;
  for ( y = 0 ;
  y < image -> height ;
```

## reveal_clean_7664_16077
- **IDs**: `reveal:train:7664` -> `reveal:train:16077` | **func**: `set_fixed_partitioning` | **project**: `chrome` | **sim**: 0.9886 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void set_fixed_partitioning ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * * mi_8x8 , int mi_row , int mi_col , BLOCK_SIZE bsize )`
- **after_sig**: `static void set_fixed_partitioning ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * mi_8x8 , int mi_row , int mi_col , BLOCK_SIZE bsize )`
```diff
--- reveal:train:7664
+++ reveal:train:16077
@@ -1,6 +1,6 @@
-static void set_fixed_partitioning ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * * mi_8x8 , int mi_row , int mi_col , BLOCK_SIZE bsize ) {
+static void set_fixed_partitioning ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * mi_8x8 , int mi_row , int mi_col , BLOCK_SIZE bsize ) {
  VP9_COMMON * const cm = & cpi -> common ;
  const int mis = cm -> mi_stride ;
  const int row8x8_remaining = tile -> mi_row_end - mi_row ;
  const int col8x8_remaining = tile -> mi_col_end - mi_col ;
  int block_row , block_col ;
@@ -14,12 +14,12 @@
  block_row += bh ) {
  for ( block_col = 0 ;
  block_col < MI_BLOCK_SIZE ;
  block_col += bw ) {
  int index = block_row * mis + block_col ;
- mi_8x8 [ index ] = mi_upper_left + index ;
- mi_8x8 [ index ] -> mbmi . sb_type = bsize ;
+ mi_8x8 [ index ] . src_mi = mi_upper_left + index ;
+ mi_8x8 [ index ] . src_mi -> mbmi . sb_type = bsize ;
  }
  }
  }
  else {
  set_partial_b64x64_partition ( mi_upper_left , mis , bh , bw , row8x8_remaining , col8x8_remaining , bsize , mi_8x8 ) ;
```

## reveal_clean_7667_7420
- **IDs**: `reveal:train:7667` -> `reveal:train:7420` | **func**: `srec_scan` | **project**: `debian` | **sim**: 0.9716 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:7667
+++ reveal:train:7420
@@ -90,11 +90,11 @@
  }
  break ;
  case 'S' : {
  file_ptr pos ;
  char hdr [ 3 ] ;
- unsigned int bytes ;
+ unsigned int bytes , min_bytes ;
  bfd_vma address ;
  bfd_byte * data ;
  unsigned char check_sum ;
  pos = bfd_tell ( abfd ) - 1 ;
  if ( bfd_bread ( hdr , ( bfd_size_type ) 3 , abfd ) != 3 ) goto error_return ;
@@ -103,17 +103,25 @@
  else c = hdr [ 2 ] ;
  srec_bad_byte ( abfd , lineno , c , error ) ;
  goto error_return ;
  }
  check_sum = bytes = HEX ( hdr + 1 ) ;
+ min_bytes = 3 ;
+ if ( hdr [ 0 ] == '2' || hdr [ 0 ] == '8' ) min_bytes = 4 ;
+ else if ( hdr [ 0 ] == '3' || hdr [ 0 ] == '7' ) min_bytes = 5 ;
+ if ( bytes < min_bytes ) {
+ ( * _bfd_error_handler ) ( _ ( "%B:%d: byte count %d too small\n" ) , abfd , lineno , bytes ) ;
+ bfd_set_error ( bfd_error_bad_value ) ;
+ goto error_return ;
+ }
  if ( bytes * 2 > bufsize ) {
  if ( buf != NULL ) free ( buf ) ;
  buf = ( bfd_byte * ) bfd_malloc ( ( bfd_size_type ) bytes * 2 ) ;
  if ( buf == NULL ) goto error_return ;
  bufsize = bytes * 2 ;
  }
- if ( bytes == 0 || bfd_bread ( buf , ( bfd_size_type ) bytes * 2 , abfd ) != bytes * 2 ) goto error_return ;
+ if ( bfd_bread ( buf , ( bfd_size_type ) bytes * 2 , abfd ) != bytes * 2 ) goto error_return ;
  -- bytes ;
  address = 0 ;
  data = buf ;
  switch ( hdr [ 0 ] ) {
  case '0' : case '5' : sec = NULL ;
```

## reveal_clean_7677_11827
- **IDs**: `reveal:train:7677` -> `reveal:train:11827` | **func**: `svq1_encode_frame` | **project**: `debian` | **sim**: 0.9952 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7677
+++ reveal:train:11827
@@ -10,12 +10,12 @@
  if ( avctx -> pix_fmt != AV_PIX_FMT_YUV410P ) {
  av_log ( avctx , AV_LOG_ERROR , "unsupported pixel format\n" ) ;
  return - 1 ;
  }
  if ( ! s -> current_picture . data [ 0 ] ) {
- ff_get_buffer ( avctx , & s -> current_picture ) ;
- ff_get_buffer ( avctx , & s -> last_picture ) ;
+ ff_get_buffer ( avctx , & s -> current_picture , 0 ) ;
+ ff_get_buffer ( avctx , & s -> last_picture , 0 ) ;
  s -> scratchbuf = av_malloc ( s -> current_picture . linesize [ 0 ] * 16 * 2 ) ;
  }
  temp = s -> current_picture ;
  s -> current_picture = s -> last_picture ;
  s -> last_picture = temp ;
```

## reveal_clean_7683_10718
- **IDs**: `reveal:train:7683` -> `reveal:train:10718` | **func**: `vp9_cyclic_refresh_setup` | **project**: `chrome` | **sim**: 0.995 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7683
+++ reveal:train:10718
@@ -14,11 +14,11 @@
  else {
  int qindex_delta = 0 ;
  int i , block_count , bl_index , sb_rows , sb_cols , sbs_in_frame ;
  int xmis , ymis , x , y , qindex2 ;
  const float rate_ratio_qdelta = 2.0 ;
- const double q = vp9_convert_qindex_to_q ( cm -> base_qindex ) ;
+ const double q = vp9_convert_qindex_to_q ( cm -> base_qindex , cm -> bit_depth ) ;
  vp9_clear_system_state ( ) ;
  cr -> max_sbs_perframe = 10 ;
  cr -> max_qdelta_perc = 50 ;
  cr -> min_block_size = BLOCK_8X8 ;
  cr -> time_for_refresh = 1 ;
@@ -33,11 +33,11 @@
  vp9_enable_segmentation ( & cm -> seg ) ;
  vp9_clearall_segfeatures ( seg ) ;
  seg -> abs_delta = SEGMENT_DELTADATA ;
  vp9_disable_segfeature ( seg , 0 , SEG_LVL_ALT_Q ) ;
  vp9_enable_segfeature ( seg , 1 , SEG_LVL_ALT_Q ) ;
- qindex_delta = vp9_compute_qdelta_by_rate ( rc , cm -> frame_type , cm -> base_qindex , rate_ratio_qdelta ) ;
+ qindex_delta = vp9_compute_qdelta_by_rate ( rc , cm -> frame_type , cm -> base_qindex , rate_ratio_qdelta , cm -> bit_depth ) ;
  if ( - qindex_delta > cr -> max_qdelta_perc * cm -> base_qindex / 100 ) qindex_delta = - cr -> max_qdelta_perc * cm -> base_qindex / 100 ;
  qindex2 = clamp ( cm -> base_qindex + cm -> y_dc_delta_q + qindex_delta , 0 , MAXQ ) ;
  cr -> rdmult = vp9_compute_rd_mult ( cpi , qindex2 ) ;
  vp9_set_segdata ( seg , 1 , SEG_LVL_ALT_Q , qindex_delta ) ;
  sb_cols = ( cm -> mi_cols + MI_BLOCK_SIZE - 1 ) / MI_BLOCK_SIZE ;
```

## reveal_clean_7828_4283
- **IDs**: `reveal:train:7828` -> `reveal:train:4283` | **func**: `_ISCIIGetUnicodeSet` | **project**: `chrome` | **sim**: 0.956 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static void _ISCIIGetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _ISCIIGetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode )`
```diff
--- reveal:train:7828
+++ reveal:train:4283
@@ -1,6 +1,9 @@
-static void _ISCIIGetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _ISCIIGetUnicodeSet ( const UConverter * cnv , const USetAdder * sa , UConverterUnicodeSet which , UErrorCode * pErrorCode ) {
+ ( void ) cnv ;
+ ( void ) which ;
+ ( void ) pErrorCode ;
  int32_t idx , script ;
  uint8_t mask ;
  sa -> addRange ( sa -> set , 0 , ASCII_END ) ;
  for ( script = DEVANAGARI ;
  script <= MALAYALAM ;
```

## reveal_clean_7831_10227
- **IDs**: `reveal:train:7831` -> `reveal:train:10227` | **func**: `xps_parse_glyphs` | **project**: `debian` | **sim**: 0.9992 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:7831
+++ reveal:train:10227
@@ -130,11 +130,11 @@
  fill_opacity_att = fz_xml_att ( fill_tag , "Opacity" ) ;
  fill_att = fz_xml_att ( fill_tag , "Color" ) ;
  fill_tag = NULL ;
  }
  if ( fill_att ) {
- float samples [ 32 ] ;
+ float samples [ FZ_MAX_COLORS ] ;
  fz_colorspace * colorspace ;
  xps_parse_color ( doc , base_uri , fill_att , & colorspace , samples ) ;
  if ( fill_opacity_att ) samples [ 0 ] *= fz_atof ( fill_opacity_att ) ;
  xps_set_color ( doc , colorspace , samples ) ;
  fz_fill_text ( doc -> dev , text , & local_ctm , doc -> colorspace , doc -> color , doc -> alpha ) ;
```

## reveal_clean_7862_10178
- **IDs**: `reveal:train:7862` -> `reveal:train:10178` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9665 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:7862
+++ reveal:train:10178
@@ -1,22 +1,20 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  const uint32_t * src = ( const uint32_t * ) avpkt -> data ;
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  int width = avctx -> width ;
  int y = 0 ;
  uint16_t * ydst , * udst , * vdst , * yend ;
  int ret ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
  if ( avpkt -> size < avctx -> width * avctx -> height * 8 / 3 ) {
  av_log ( avctx , AV_LOG_ERROR , "Packet too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  if ( avpkt -> size > avctx -> width * avctx -> height * 8 / 3 ) {
  av_log_ask_for_sample ( avctx , "Probably padded data\n" ) ;
  }
- pic -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , pic ) ) < 0 ) return ret ;
+ if ( ( ret = ff_get_buffer ( avctx , pic , 0 ) ) < 0 ) return ret ;
  ydst = ( uint16_t * ) pic -> data [ 0 ] ;
  udst = ( uint16_t * ) pic -> data [ 1 ] ;
  vdst = ( uint16_t * ) pic -> data [ 2 ] ;
  yend = ydst + width ;
  pic -> pict_type = AV_PICTURE_TYPE_I ;
@@ -61,8 +59,7 @@
  yend = ydst + width ;
  if ( ++ y >= avctx -> height ) break ;
  }
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * avctx -> coded_frame ;
  return avpkt -> size ;
  }
```

## reveal_clean_7876_12021
- **IDs**: `reveal:train:7876` -> `reveal:train:12021` | **func**: `get_delta` | **project**: `debian` | **sim**: 0.98 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7876
+++ reveal:train:12021
@@ -2,11 +2,11 @@
  int i ;
  struct commit * commit ;
  struct object_list * * p = & objects ;
  int count = 0 ;
  while ( ( commit = get_revision ( revs ) ) != NULL ) {
- p = process_tree ( commit -> tree , p , NULL , "" ) ;
+ p = process_tree ( commit -> tree , p ) ;
  commit -> object . flags |= LOCAL ;
  if ( ! ( commit -> object . flags & UNINTERESTING ) ) count += add_send_request ( & commit -> object , lock ) ;
  }
  for ( i = 0 ;
  i < revs -> pending . nr ;
@@ -19,15 +19,15 @@
  obj -> flags |= SEEN ;
  p = add_one_object ( obj , p ) ;
  continue ;
  }
  if ( obj -> type == OBJ_TREE ) {
- p = process_tree ( ( struct tree * ) obj , p , NULL , name ) ;
+ p = process_tree ( ( struct tree * ) obj , p ) ;
  continue ;
  }
  if ( obj -> type == OBJ_BLOB ) {
- p = process_blob ( ( struct blob * ) obj , p , NULL , name ) ;
+ p = process_blob ( ( struct blob * ) obj , p ) ;
  continue ;
  }
  die ( "unknown pending object %s (%s)" , oid_to_hex ( & obj -> oid ) , name ) ;
  }
  while ( objects ) {
```

## reveal_clean_7908_12032
- **IDs**: `reveal:train:7908` -> `reveal:train:12032` | **func**: `twin_decode_frame` | **project**: `debian` | **sim**: 0.9971 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:7908
+++ reveal:train:12032
@@ -15,11 +15,11 @@
  av_log ( avctx , AV_LOG_ERROR , "Frame too small (%d bytes). Truncated file?\n" , buf_size ) ;
  return AVERROR ( EINVAL ) ;
  }
  if ( tctx -> discarded_packets >= 2 ) {
  frame -> nb_samples = mtab -> size ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  out = ( float * * ) frame -> extended_data ;
  }
```

## reveal_clean_7909_10923
- **IDs**: `reveal:train:7909` -> `reveal:train:10923` | **func**: `bn_mul_comba4` | **project**: `debian` | **sim**: 0.9941 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:7909
+++ reveal:train:10923
@@ -1,7 +1,6 @@
 void bn_mul_comba4 ( BN_ULONG * r , BN_ULONG * a , BN_ULONG * b ) {
- BN_ULONG t1 , t2 ;
  BN_ULONG c1 , c2 , c3 ;
  c1 = 0 ;
  c2 = 0 ;
  c3 = 0 ;
  mul_add_c ( a [ 0 ] , b [ 0 ] , c1 , c2 , c3 ) ;
```

## reveal_clean_7912_15054
- **IDs**: `reveal:train:7912` -> `reveal:train:15054` | **func**: `Type_MLU_Read` | **project**: `debian` | **sim**: 0.9835 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:7912
+++ reveal:train:15054
@@ -24,10 +24,11 @@
  if ( ! _cmsReadUInt16Number ( io , & mlu -> Entries [ i ] . Language ) ) goto Error ;
  if ( ! _cmsReadUInt16Number ( io , & mlu -> Entries [ i ] . Country ) ) goto Error ;
  if ( ! _cmsReadUInt32Number ( io , & Len ) ) goto Error ;
  if ( ! _cmsReadUInt32Number ( io , & Offset ) ) goto Error ;
  if ( Offset < ( SizeOfHeader + 8 ) ) goto Error ;
+ if ( ( Offset + Len ) > SizeOfTag + 8 ) goto Error ;
  BeginOfThisString = Offset - SizeOfHeader - 8 ;
  mlu -> Entries [ i ] . Len = ( Len * sizeof ( wchar_t ) ) / sizeof ( cmsUInt16Number ) ;
  mlu -> Entries [ i ] . StrW = ( BeginOfThisString * sizeof ( wchar_t ) ) / sizeof ( cmsUInt16Number ) ;
  EndOfThisString = BeginOfThisString + Len ;
  if ( EndOfThisString > LargestPosition ) LargestPosition = EndOfThisString ;
```

## reveal_clean_7931_15174
- **IDs**: `reveal:train:7931` -> `reveal:train:15174` | **func**: `process_gitlink` | **project**: `debian` | **sim**: 0.9706 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `static void process_gitlink ( struct rev_info * revs , const unsigned char * sha1 , show_object_fn show , struct name_path * path , const char * name , void * cb_data )`
- **after_sig**: `static void process_gitlink ( struct rev_info * revs , const unsigned char * sha1 , show_object_fn show , struct strbuf * path , const char * name , void * cb_data )`
```diff
--- reveal:train:7931
+++ reveal:train:15174
@@ -1,2 +1,2 @@
-static void process_gitlink ( struct rev_info * revs , const unsigned char * sha1 , show_object_fn show , struct name_path * path , const char * name , void * cb_data ) {
+static void process_gitlink ( struct rev_info * revs , const unsigned char * sha1 , show_object_fn show , struct strbuf * path , const char * name , void * cb_data ) {
  }
```

## reveal_clean_7954_4220
- **IDs**: `reveal:train:7954` -> `reveal:train:4220` | **func**: `u_printf_string_handler` | **project**: `chrome` | **sim**: 0.9891 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:7954
+++ reveal:train:4220
@@ -1,6 +1,7 @@
 static int32_t u_printf_string_handler ( const u_printf_stream_handler * handler , void * context , ULocaleBundle * formatBundle , const u_printf_spec_info * info , const ufmt_args * args ) {
+ ( void ) formatBundle ;
  UChar * s ;
  UChar buffer [ UFMT_DEFAULT_BUFFER_SIZE ] ;
  int32_t len , written ;
  int32_t argSize ;
  const char * arg = ( const char * ) ( args [ 0 ] . ptrValue ) ;
```

## reveal_clean_7958_226
- **IDs**: `reveal:train:7958` -> `reveal:train:226` | **func**: `rb_dlhandle_initialize` | **project**: `debian` | **sim**: 0.9926 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:7958
+++ reveal:train:226
@@ -7,14 +7,14 @@
  const char * err ;
  switch ( rb_scan_args ( argc , argv , "02" , & lib , & flag ) ) {
  case 0 : clib = NULL ;
  cflag = RTLD_LAZY | RTLD_GLOBAL ;
  break ;
- case 1 : clib = NIL_P ( lib ) ? NULL : StringValuePtr ( lib ) ;
+ case 1 : clib = NIL_P ( lib ) ? NULL : SafeStringValuePtr ( lib ) ;
  cflag = RTLD_LAZY | RTLD_GLOBAL ;
  break ;
- case 2 : clib = NIL_P ( lib ) ? NULL : StringValuePtr ( lib ) ;
+ case 2 : clib = NIL_P ( lib ) ? NULL : SafeStringValuePtr ( lib ) ;
  cflag = NUM2INT ( flag ) ;
  break ;
  default : rb_bug ( "rb_dlhandle_new" ) ;
  }
  ptr = dlopen ( clib , cflag ) ;
```

## reveal_clean_7964_741
- **IDs**: `reveal:train:7964` -> `reveal:train:741` | **func**: `ucnv_toUnicode_UTF8` | **project**: `chrome` | **sim**: 0.999 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void ucnv_toUnicode_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV ucnv_toUnicode_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:7964
+++ reveal:train:741
@@ -1,6 +1,6 @@
-static void ucnv_toUnicode_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV ucnv_toUnicode_UTF8 ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  UConverter * cnv = args -> converter ;
  const unsigned char * mySource = ( unsigned char * ) args -> source ;
  UChar * myTarget = args -> target ;
  const unsigned char * sourceLimit = ( unsigned char * ) args -> sourceLimit ;
  const UChar * targetLimit = args -> targetLimit ;
```

## reveal_clean_7978_17245
- **IDs**: `reveal:train:7978` -> `reveal:train:17245` | **func**: `vp9_idct4x4_16_add_c` | **project**: `chrome` | **sim**: 0.9765 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct4x4_16_add_c ( const int16_t * input , uint8_t * dest , int stride )`
- **after_sig**: `void vp9_idct4x4_16_add_c ( const tran_low_t * input , uint8_t * dest , int stride )`
```diff
--- reveal:train:7978
+++ reveal:train:17245
@@ -1,10 +1,10 @@
-void vp9_idct4x4_16_add_c ( const int16_t * input , uint8_t * dest , int stride ) {
- int16_t out [ 4 * 4 ] ;
- int16_t * outptr = out ;
+void vp9_idct4x4_16_add_c ( const tran_low_t * input , uint8_t * dest , int stride ) {
+ tran_low_t out [ 4 * 4 ] ;
+ tran_low_t * outptr = out ;
  int i , j ;
- int16_t temp_in [ 4 ] , temp_out [ 4 ] ;
+ tran_low_t temp_in [ 4 ] , temp_out [ 4 ] ;
  for ( i = 0 ;
  i < 4 ;
  ++ i ) {
  idct4 ( input , outptr ) ;
  input += 4 ;
```

## reveal_clean_8007_9392
- **IDs**: `reveal:train:8007` -> `reveal:train:9392` | **func**: `challenge_h` | **project**: `debian` | **sim**: 0.9595 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:8007
+++ reveal:train:9392
@@ -14,7 +14,12 @@
  if ( ! hex2bin ( buffer , c -> mychallenge , len ) ) {
  logger ( LOG_ERR , "Got bad %s from %s(%s): %s" , "CHALLENGE" , c -> name , c -> hostname , "invalid challenge" ) ;
  return false ;
  }
  c -> allow_request = CHAL_REPLY ;
+ if ( c -> outgoing ) {
  return send_chal_reply ( c ) ;
  }
+ else {
+ return true ;
+ }
+ }
```

## reveal_clean_8059_2463
- **IDs**: `reveal:train:8059` -> `reveal:train:2463` | **func**: `evhttp_send_reply_end` | **project**: `chrome` | **sim**: 0.9041 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:8059
+++ reveal:train:2463
@@ -1,7 +1,12 @@
 void evhttp_send_reply_end ( struct evhttp_request * req ) {
  struct evhttp_connection * evcon = req -> evcon ;
+ if ( evcon == NULL ) {
+ evhttp_request_free ( req ) ;
+ return ;
+ }
+ req -> userdone = 1 ;
  if ( req -> chunked ) {
  evbuffer_add ( req -> evcon -> output_buffer , "0\r\n\r\n" , 5 ) ;
  evhttp_write_buffer ( req -> evcon , evhttp_send_done , NULL ) ;
  req -> chunked = 0 ;
  }
```

## reveal_clean_8066_14208
- **IDs**: `reveal:train:8066` -> `reveal:train:14208` | **func**: `alloc_mode_context` | **project**: `chrome` | **sim**: 0.9279 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8066
+++ reveal:train:14208
@@ -8,14 +8,14 @@
  i < MAX_MB_PLANE ;
  ++ i ) {
  for ( k = 0 ;
  k < 3 ;
  ++ k ) {
- CHECK_MEM_ERROR ( cm , ctx -> coeff [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( int16_t ) ) ) ;
- CHECK_MEM_ERROR ( cm , ctx -> qcoeff [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( int16_t ) ) ) ;
- CHECK_MEM_ERROR ( cm , ctx -> dqcoeff [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( int16_t ) ) ) ;
- CHECK_MEM_ERROR ( cm , ctx -> eobs [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( uint16_t ) ) ) ;
+ CHECK_MEM_ERROR ( cm , ctx -> coeff [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( * ctx -> coeff [ i ] [ k ] ) ) ) ;
+ CHECK_MEM_ERROR ( cm , ctx -> qcoeff [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( * ctx -> qcoeff [ i ] [ k ] ) ) ) ;
+ CHECK_MEM_ERROR ( cm , ctx -> dqcoeff [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( * ctx -> dqcoeff [ i ] [ k ] ) ) ) ;
+ CHECK_MEM_ERROR ( cm , ctx -> eobs [ i ] [ k ] , vpx_memalign ( 16 , num_pix * sizeof ( * ctx -> eobs [ i ] [ k ] ) ) ) ;
  ctx -> coeff_pbuf [ i ] [ k ] = ctx -> coeff [ i ] [ k ] ;
  ctx -> qcoeff_pbuf [ i ] [ k ] = ctx -> qcoeff [ i ] [ k ] ;
  ctx -> dqcoeff_pbuf [ i ] [ k ] = ctx -> dqcoeff [ i ] [ k ] ;
  ctx -> eobs_pbuf [ i ] [ k ] = ctx -> eobs [ i ] [ k ] ;
  }
```

## reveal_clean_8070_13264
- **IDs**: `reveal:train:8070` -> `reveal:train:13264` | **func**: `init_config` | **project**: `chrome` | **sim**: 0.9664 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:8070
+++ reveal:train:13264
@@ -2,11 +2,12 @@
  VP9_COMMON * const cm = & cpi -> common ;
  cpi -> oxcf = * oxcf ;
  cpi -> framerate = oxcf -> init_framerate ;
  cm -> profile = oxcf -> profile ;
  cm -> bit_depth = oxcf -> bit_depth ;
- cm -> color_space = UNKNOWN ;
+ # if CONFIG_VP9_HIGHBITDEPTH cm -> use_highbitdepth = oxcf -> use_highbitdepth ;
+ # endif cm -> color_space = UNKNOWN ;
  cm -> width = oxcf -> width ;
  cm -> height = oxcf -> height ;
  vp9_alloc_compressor_data ( cpi ) ;
  cpi -> svc . number_spatial_layers = oxcf -> ss_number_layers ;
  cpi -> svc . number_temporal_layers = oxcf -> ts_number_layers ;
```

## reveal_clean_8077_16867
- **IDs**: `reveal:train:8077` -> `reveal:train:16867` | **func**: `gdev_pdf_put_params_impl` | **project**: `debian` | **sim**: 0.9991 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8077
+++ reveal:train:16867
@@ -43,11 +43,11 @@
  default : param_signal_error ( plist , param_name , code ) ;
  return code ;
  case 1 : break ;
  }
  }
- ecode = param_read_bool ( plist , "LockDistillerParams" , & locked ) ;
+ ecode = param_read_bool ( plist , ( param_name = "LockDistillerParams" ) , & locked ) ;
  if ( ecode < 0 ) param_signal_error ( plist , param_name , ecode ) ;
  {
  int efo = 1 ;
  ecode = param_put_int ( plist , ( param_name = ".EmbedFontObjects" ) , & efo , ecode ) ;
  if ( ecode < 0 ) param_signal_error ( plist , param_name , ecode ) ;
```

## reveal_clean_8123_9075
- **IDs**: `reveal:train:8123` -> `reveal:train:9075` | **func**: `ipvideo_decode_block_opcode_0xF` | **project**: `debian` | **sim**: 0.9835 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xF ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xF ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:8123
+++ reveal:train:9075
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xF ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xF ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  unsigned char sample [ 2 ] ;
  sample [ 0 ] = bytestream2_get_byte ( & s -> stream_ptr ) ;
  sample [ 1 ] = bytestream2_get_byte ( & s -> stream_ptr ) ;
  for ( y = 0 ;
```

## reveal_clean_8160_5170
- **IDs**: `reveal:train:8160` -> `reveal:train:5170` | **func**: `get_minq_index` | **project**: `chrome` | **sim**: 0.9605 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int get_minq_index ( double maxq , double x3 , double x2 , double x1 )`
- **after_sig**: `static int get_minq_index ( double maxq , double x3 , double x2 , double x1 , vpx_bit_depth_t bit_depth )`
```diff
--- reveal:train:8160
+++ reveal:train:5170
@@ -1,9 +1,11 @@
-static int get_minq_index ( double maxq , double x3 , double x2 , double x1 ) {
+static int get_minq_index ( double maxq , double x3 , double x2 , double x1 , vpx_bit_depth_t bit_depth ) {
  int i ;
  const double minqtarget = MIN ( ( ( x3 * maxq + x2 ) * maxq + x1 ) * maxq , maxq ) ;
  if ( minqtarget <= 2.0 ) return 0 ;
  for ( i = 0 ;
  i < QINDEX_RANGE ;
- i ++ ) if ( minqtarget <= vp9_convert_qindex_to_q ( i ) ) return i ;
+ i ++ ) {
+ if ( minqtarget <= vp9_convert_qindex_to_q ( i , bit_depth ) ) return i ;
+ }
  return QINDEX_RANGE - 1 ;
  }
```

## reveal_clean_8171_13113
- **IDs**: `reveal:train:8171` -> `reveal:train:13113` | **func**: `vdpau_h264_set_reference_frames` | **project**: `debian` | **sim**: 0.9874 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8171
+++ reveal:train:13113
@@ -14,25 +14,25 @@
  ++ i ) {
  Picture * pic = lp [ i ] ;
  VdpReferenceFrameH264 * rf2 ;
  VdpVideoSurface surface_ref ;
  int pic_frame_idx ;
- if ( ! pic || ! pic -> f . reference ) continue ;
+ if ( ! pic || ! pic -> reference ) continue ;
  pic_frame_idx = pic -> long_ref ? pic -> pic_id : pic -> frame_num ;
  surface_ref = ff_vdpau_get_surface_id ( pic ) ;
  rf2 = & info -> referenceFrames [ 0 ] ;
  while ( rf2 != rf ) {
  if ( ( rf2 -> surface == surface_ref ) && ( rf2 -> is_long_term == pic -> long_ref ) && ( rf2 -> frame_idx == pic_frame_idx ) ) break ;
  ++ rf2 ;
  }
  if ( rf2 != rf ) {
- rf2 -> top_is_reference |= ( pic -> f . reference & PICT_TOP_FIELD ) ? VDP_TRUE : VDP_FALSE ;
- rf2 -> bottom_is_reference |= ( pic -> f . reference & PICT_BOTTOM_FIELD ) ? VDP_TRUE : VDP_FALSE ;
+ rf2 -> top_is_reference |= ( pic -> reference & PICT_TOP_FIELD ) ? VDP_TRUE : VDP_FALSE ;
+ rf2 -> bottom_is_reference |= ( pic -> reference & PICT_BOTTOM_FIELD ) ? VDP_TRUE : VDP_FALSE ;
  continue ;
  }
  if ( rf >= & info -> referenceFrames [ H264_RF_COUNT ] ) continue ;
- vdpau_h264_set_rf ( rf , pic , pic -> f . reference ) ;
+ vdpau_h264_set_rf ( rf , pic , pic -> reference ) ;
  ++ rf ;
  }
  }
  for ( ;
  rf < & info -> referenceFrames [ H264_RF_COUNT ] ;
```

## reveal_clean_8207_12975
- **IDs**: `reveal:train:8207` -> `reveal:train:12975` | **func**: `_enumTypeValue` | **project**: `chrome` | **sim**: 0.8936 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:8207
+++ reveal:train:12975
@@ -1,3 +1,4 @@
 static uint32_t U_CALLCONV _enumTypeValue ( const void * context , uint32_t value ) {
+ ( void ) context ;
  return GET_CATEGORY ( value ) ;
  }
```

## reveal_clean_8230_2296
- **IDs**: `reveal:train:8230` -> `reveal:train:2296` | **func**: `pcm_decode_frame` | **project**: `debian` | **sim**: 0.9992 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:8230
+++ reveal:train:2296
@@ -32,11 +32,11 @@
  }
  else buf_size -= buf_size % n ;
  }
  n = buf_size / sample_size ;
  frame -> nb_samples = n * samples_per_block / avctx -> channels ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = frame -> data [ 0 ] ;
  switch ( avctx -> codec -> id ) {
```

## reveal_clean_8233_10088
- **IDs**: `reveal:train:8233` -> `reveal:train:10088` | **func**: `vp9_get_tx_size_context` | **project**: `chrome` | **sim**: 0.993 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8233
+++ reveal:train:10088
@@ -1,7 +1,7 @@
 int vp9_get_tx_size_context ( const MACROBLOCKD * xd ) {
- const int max_tx_size = max_txsize_lookup [ xd -> mi [ 0 ] -> mbmi . sb_type ] ;
+ const int max_tx_size = max_txsize_lookup [ xd -> mi [ 0 ] . src_mi -> mbmi . sb_type ] ;
  const MB_MODE_INFO * const above_mbmi = get_mbmi ( get_above_mi ( xd ) ) ;
  const MB_MODE_INFO * const left_mbmi = get_mbmi ( get_left_mi ( xd ) ) ;
  const int has_above = above_mbmi != NULL ;
  const int has_left = left_mbmi != NULL ;
  int above_ctx = ( has_above && ! above_mbmi -> skip ) ? ( int ) above_mbmi -> tx_size : max_tx_size ;
```

## reveal_clean_8239_8757
- **IDs**: `reveal:train:8239` -> `reveal:train:8757` | **func**: `kadm5_create_policy_internal` | **project**: `debian` | **sim**: 0.981 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:8239
+++ reveal:train:8757
@@ -40,12 +40,10 @@
  if ( ! ( mask & KADM5_PW_HISTORY_NUM ) ) pent . pw_history_num = MIN_PW_HISTORY ;
  else {
  if ( entry -> pw_history_num < MIN_PW_HISTORY ) return KADM5_BAD_HISTORY ;
  else pent . pw_history_num = entry -> pw_history_num ;
  }
- if ( ! ( mask & KADM5_REF_COUNT ) ) pent . policy_refcnt = 0 ;
- else pent . policy_refcnt = entry -> policy_refcnt ;
  if ( handle -> api_version >= KADM5_API_VERSION_4 ) {
  if ( ! ( mask & KADM5_POLICY_ATTRIBUTES ) ) pent . attributes = 0 ;
  else pent . attributes = entry -> attributes ;
  if ( ! ( mask & KADM5_POLICY_MAX_LIFE ) ) pent . max_life = 0 ;
  else pent . max_life = entry -> max_life ;
```
