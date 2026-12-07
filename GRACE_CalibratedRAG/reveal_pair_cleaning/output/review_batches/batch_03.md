# ReVeal Stage 1 Candidates — Batch 03/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_1806_1706
- **IDs**: `reveal:train:1806` -> `reveal:train:1706` | **func**: `vc1_pred_dc` | **project**: `debian` | **sim**: 0.9914 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:1806
+++ reveal:train:1706
@@ -7,26 +7,26 @@
  wrap = s -> block_wrap [ n ] ;
  dc_val = s -> dc_val [ 0 ] + s -> block_index [ n ] ;
  c = dc_val [ - 1 ] ;
  b = dc_val [ - 1 - wrap ] ;
  a = dc_val [ - wrap ] ;
- q1 = s -> current_picture . f . qscale_table [ mb_pos ] ;
+ q1 = s -> current_picture . qscale_table [ mb_pos ] ;
  dqscale_index = s -> y_dc_scale_table [ q1 ] - 1 ;
  if ( dqscale_index < 0 ) return 0 ;
  if ( c_avail && ( n != 1 && n != 3 ) ) {
- q2 = s -> current_picture . f . qscale_table [ mb_pos - 1 ] ;
+ q2 = s -> current_picture . qscale_table [ mb_pos - 1 ] ;
  if ( q2 && q2 != q1 ) c = ( c * s -> y_dc_scale_table [ q2 ] * ff_vc1_dqscale [ dqscale_index ] + 0x20000 ) >> 18 ;
  }
  if ( a_avail && ( n != 2 && n != 3 ) ) {
- q2 = s -> current_picture . f . qscale_table [ mb_pos - s -> mb_stride ] ;
+ q2 = s -> current_picture . qscale_table [ mb_pos - s -> mb_stride ] ;
  if ( q2 && q2 != q1 ) a = ( a * s -> y_dc_scale_table [ q2 ] * ff_vc1_dqscale [ dqscale_index ] + 0x20000 ) >> 18 ;
  }
  if ( a_avail && c_avail && ( n != 3 ) ) {
  int off = mb_pos ;
  if ( n != 1 ) off -- ;
  if ( n != 2 ) off -= s -> mb_stride ;
- q2 = s -> current_picture . f . qscale_table [ off ] ;
+ q2 = s -> current_picture . qscale_table [ off ] ;
  if ( q2 && q2 != q1 ) b = ( b * s -> y_dc_scale_table [ q2 ] * ff_vc1_dqscale [ dqscale_index ] + 0x20000 ) >> 18 ;
  }
  if ( a_avail && c_avail ) {
  if ( abs ( a - b ) <= abs ( b - c ) ) {
  pred = c ;
```

## reveal_clean_1840_184
- **IDs**: `reveal:train:1840` -> `reveal:train:184` | **func**: `rv34_decode_intra_mb_header` | **project**: `debian` | **sim**: 0.9916 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:1840
+++ reveal:train:184
@@ -3,21 +3,21 @@
  GetBitContext * gb = & s -> gb ;
  int mb_pos = s -> mb_x + s -> mb_y * s -> mb_stride ;
  int t ;
  r -> is16 = get_bits1 ( gb ) ;
  if ( r -> is16 ) {
- s -> current_picture_ptr -> f . mb_type [ mb_pos ] = MB_TYPE_INTRA16x16 ;
+ s -> current_picture_ptr -> mb_type [ mb_pos ] = MB_TYPE_INTRA16x16 ;
  r -> block_type = RV34_MB_TYPE_INTRA16x16 ;
  t = get_bits ( gb , 2 ) ;
  fill_rectangle ( intra_types , 4 , 4 , r -> intra_types_stride , t , sizeof ( intra_types [ 0 ] ) ) ;
  r -> luma_vlc = 2 ;
  }
  else {
  if ( ! r -> rv30 ) {
  if ( ! get_bits1 ( gb ) ) av_log ( s -> avctx , AV_LOG_ERROR , "Need DQUANT\n" ) ;
  }
- s -> current_picture_ptr -> f . mb_type [ mb_pos ] = MB_TYPE_INTRA ;
+ s -> current_picture_ptr -> mb_type [ mb_pos ] = MB_TYPE_INTRA ;
  r -> block_type = RV34_MB_TYPE_INTRA ;
  if ( r -> decode_intra_types ( r , gb , intra_types ) < 0 ) return - 1 ;
  r -> luma_vlc = 1 ;
  }
  r -> chroma_vlc = 0 ;
```

## reveal_clean_1842_6351
- **IDs**: `reveal:train:1842` -> `reveal:train:6351` | **func**: `final_reordering_syllable` | **project**: `chrome` | **sim**: 0.9987 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:1842
+++ reveal:train:6351
@@ -84,11 +84,11 @@
  while ( new_reph_pos + 1 < end && info [ new_reph_pos + 1 ] . indic_position ( ) <= POS_AFTER_MAIN ) new_reph_pos ++ ;
  if ( new_reph_pos < end ) goto reph_move ;
  }
  if ( reph_pos == REPH_POS_AFTER_SUB ) {
  new_reph_pos = base ;
- while ( new_reph_pos < end && ! ( FLAG ( info [ new_reph_pos + 1 ] . indic_position ( ) ) & ( FLAG ( POS_POST_C ) | FLAG ( POS_AFTER_POST ) | FLAG ( POS_SMVD ) ) ) ) new_reph_pos ++ ;
+ while ( new_reph_pos < end && ! ( FLAG_SAFE ( info [ new_reph_pos + 1 ] . indic_position ( ) ) & ( FLAG ( POS_POST_C ) | FLAG ( POS_AFTER_POST ) | FLAG ( POS_SMVD ) ) ) ) new_reph_pos ++ ;
  if ( new_reph_pos < end ) goto reph_move ;
  }
  reph_step_5 : {
  new_reph_pos = start + 1 ;
  while ( new_reph_pos < base && ! is_halant_or_coeng ( info [ new_reph_pos ] ) ) new_reph_pos ++ ;
@@ -149,11 +149,11 @@
  }
  }
  break ;
  }
  }
- if ( info [ start ] . indic_position ( ) == POS_PRE_M && ( ! start || ! ( FLAG ( _hb_glyph_info_get_general_category ( & info [ start - 1 ] ) ) & FLAG_RANGE ( HB_UNICODE_GENERAL_CATEGORY_FORMAT , HB_UNICODE_GENERAL_CATEGORY_NON_SPACING_MARK ) ) ) ) info [ start ] . mask |= indic_plan -> mask_array [ INIT ] ;
+ if ( info [ start ] . indic_position ( ) == POS_PRE_M && ( ! start || ! ( FLAG_SAFE ( _hb_glyph_info_get_general_category ( & info [ start - 1 ] ) ) & FLAG_RANGE ( HB_UNICODE_GENERAL_CATEGORY_FORMAT , HB_UNICODE_GENERAL_CATEGORY_NON_SPACING_MARK ) ) ) ) info [ start ] . mask |= indic_plan -> mask_array [ INIT ] ;
  if ( hb_options ( ) . uniscribe_bug_compatible ) {
  switch ( ( hb_tag_t ) plan -> props . script ) {
  case HB_SCRIPT_TAMIL : case HB_SCRIPT_SINHALA : break ;
  default : buffer -> merge_clusters ( start , end ) ;
  break ;
```

## reveal_clean_1845_7684
- **IDs**: `reveal:train:1845` -> `reveal:train:7684` | **func**: `pdf_load_xobject` | **project**: `debian` | **sim**: 0.9132 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:1845
+++ reveal:train:7684
@@ -1,7 +1,8 @@
 pdf_xobject * pdf_load_xobject ( fz_context * ctx , pdf_document * doc , pdf_obj * dict ) {
  pdf_xobject * form ;
+ if ( ! pdf_is_stream ( ctx , dict ) ) fz_throw ( ctx , FZ_ERROR_SYNTAX , "XObject must be a stream" ) ;
  if ( ( form = pdf_find_item ( ctx , pdf_drop_xobject_imp , dict ) ) != NULL ) return form ;
  form = fz_malloc_struct ( ctx , pdf_xobject ) ;
  FZ_INIT_STORABLE ( form , 1 , pdf_drop_xobject_imp ) ;
  form -> obj = NULL ;
  form -> iteration = 0 ;
```

## reveal_clean_1852_2857
- **IDs**: `reveal:train:1852` -> `reveal:train:2857` | **func**: `proto_register_AllJoyn` | **project**: `debian` | **sim**: 0.9906 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:1852
+++ reveal:train:2857
@@ -1,6 +1,7 @@
 void proto_register_AllJoyn ( void ) {
+ expert_module_t * expert_alljoyn ;
  static hf_register_info hf [ ] = {
  {
  & hf_alljoyn_ns_header , {
  "Header" , "alljoyn.header" , FT_NONE , BASE_NONE , NULL , 0x0 , NULL , HFILL }
  }
@@ -419,11 +420,20 @@
  , }
  ;
  static gint * ett [ ] = {
  & ett_alljoyn_ns , & ett_alljoyn_ns_header , & ett_alljoyn_ns_answers , & ett_alljoyn_ns_guid_string , & ett_alljoyn_ns_isat_entry , & ett_alljoyn_ns_string , & ett_alljoyn_whohas , & ett_alljoyn_string , & ett_alljoyn_isat_entry , & ett_alljoyn_mess , & ett_alljoyn_header , & ett_alljoyn_header_flags , & ett_alljoyn_mess_header_field , & ett_alljoyn_mess_header , & ett_alljoyn_mess_body_parameters , & ett_alljoyn_ardp }
  ;
+ static ei_register_info ei [ ] = {
+ {
+ & ei_alljoyn_empty_arg , {
+ "alljoyn.empty_arg" , PI_MALFORMED , PI_ERROR , "Argument is empty" , EXPFILL }
+ }
+ }
+ ;
  proto_AllJoyn_ns = proto_register_protocol ( "AllJoyn Name Service Protocol" , "AllJoyn NS" , "ajns" ) ;
  proto_AllJoyn_mess = proto_register_protocol ( "AllJoyn Message Protocol" , "AllJoyn" , "aj" ) ;
  proto_register_field_array ( proto_AllJoyn_ns , hf , array_length ( hf ) ) ;
  proto_register_subtree_array ( ett , array_length ( ett ) ) ;
+ expert_alljoyn = expert_register_protocol ( proto_AllJoyn_mess ) ;
+ expert_register_field_array ( expert_alljoyn , ei , array_length ( ei ) ) ;
  proto_AllJoyn_ardp = proto_register_protocol ( "AllJoyn Reliable Datagram Protocol" , "AllJoyn ARDP" , "ardp" ) ;
  }
```

## reveal_clean_1922_744
- **IDs**: `reveal:train:1922` -> `reveal:train:744` | **func**: `ws_snd_decode_frame` | **project**: `debian` | **sim**: 0.9985 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:1922
+++ reveal:train:744
@@ -17,11 +17,11 @@
  if ( in_size > buf_size ) {
  av_log ( avctx , AV_LOG_ERROR , "Frame data is larger than input buffer\n" ) ;
  return - 1 ;
  }
  frame -> nb_samples = out_size ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = frame -> data [ 0 ] ;
  samples_end = samples + out_size ;
```

## reveal_clean_1945_292
- **IDs**: `reveal:train:1945` -> `reveal:train:292` | **func**: `ff_draw_horiz_band` | **project**: `debian` | **sim**: 0.9981 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:1945
+++ reveal:train:292
@@ -5,11 +5,11 @@
  const int field_pic = picture_structure != PICT_FRAME ;
  if ( field_pic ) {
  h <<= 1 ;
  y <<= 1 ;
  }
- if ( ! avctx -> hwaccel && ! ( avctx -> codec -> capabilities & CODEC_CAP_HWACCEL_VDPAU ) && draw_edges && cur -> f . reference && ! ( avctx -> flags & CODEC_FLAG_EMU_EDGE ) ) {
+ if ( ! avctx -> hwaccel && ! ( avctx -> codec -> capabilities & CODEC_CAP_HWACCEL_VDPAU ) && draw_edges && cur -> reference && ! ( avctx -> flags & CODEC_FLAG_EMU_EDGE ) ) {
  int * linesize = cur -> f . linesize ;
  int sides = 0 , edge_h ;
  if ( y == 0 ) sides |= EDGE_TOP ;
  if ( y + h >= v_edge_pos ) sides |= EDGE_BOTTOM ;
  edge_h = FFMIN ( h , v_edge_pos - y ) ;
```

## reveal_clean_1967_66
- **IDs**: `reveal:train:1967` -> `reveal:train:66` | **func**: `vp8_denoiser_allocate` | **project**: `chrome` | **sim**: 0.9054 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:1967
+++ reveal:train:66
@@ -26,10 +26,24 @@
  denoiser -> denoise_state = vpx_calloc ( ( num_mb_rows * num_mb_cols ) , 1 ) ;
  vpx_memset ( denoiser -> denoise_state , 0 , ( num_mb_rows * num_mb_cols ) ) ;
  vp8_denoiser_set_parameters ( denoiser , mode ) ;
  denoiser -> nmse_source_diff = 0 ;
  denoiser -> nmse_source_diff_count = 0 ;
+ denoiser -> qp_avg = 0 ;
+ denoiser -> qp_threshold_up = 80 ;
+ denoiser -> qp_threshold_down = 128 ;
+ denoiser -> bitrate_threshold = 200000 ;
  denoiser -> threshold_aggressive_mode = 35 ;
- if ( width * height > 640 * 480 ) denoiser -> threshold_aggressive_mode = 150 ;
- else if ( width * height > 1280 * 720 ) denoiser -> threshold_aggressive_mode = 1400 ;
+ if ( width * height > 640 * 480 ) {
+ denoiser -> bitrate_threshold = 500000 ;
+ denoiser -> threshold_aggressive_mode = 100 ;
+ }
+ else if ( width * height > 960 * 540 ) {
+ denoiser -> bitrate_threshold = 800000 ;
+ denoiser -> threshold_aggressive_mode = 150 ;
+ }
+ else if ( width * height > 1280 * 720 ) {
+ denoiser -> bitrate_threshold = 2000000 ;
+ denoiser -> threshold_aggressive_mode = 1400 ;
+ }
  return 0 ;
  }
```

## reveal_clean_1988_12721
- **IDs**: `reveal:train:1988` -> `reveal:train:12721` | **func**: `block_rd_txfm` | **project**: `chrome` | **sim**: 0.9949 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:1988
+++ reveal:train:12721
@@ -1,10 +1,10 @@
 static void block_rd_txfm ( int plane , int block , BLOCK_SIZE plane_bsize , TX_SIZE tx_size , void * arg ) {
  struct rdcost_block_args * args = arg ;
  MACROBLOCK * const x = args -> x ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  int64_t rd1 , rd2 , rd ;
  if ( args -> skip ) return ;
  if ( ! is_inter_block ( mbmi ) ) {
  vp9_encode_block_intra ( x , plane , block , plane_bsize , tx_size , & mbmi -> skip ) ;
  dist_block ( plane , block , tx_size , args ) ;
@@ -13,12 +13,12 @@
  if ( x -> skip_txfm [ ( plane << 2 ) + ( block >> ( tx_size << 1 ) ) ] == 0 ) {
  vp9_xform_quant ( x , plane , block , plane_bsize , tx_size ) ;
  dist_block ( plane , block , tx_size , args ) ;
  }
  else if ( x -> skip_txfm [ ( plane << 2 ) + ( block >> ( tx_size << 1 ) ) ] == 2 ) {
- int16_t * const coeff = BLOCK_OFFSET ( x -> plane [ plane ] . coeff , block ) ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( xd -> plane [ plane ] . dqcoeff , block ) ;
+ tran_low_t * const coeff = BLOCK_OFFSET ( x -> plane [ plane ] . coeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( xd -> plane [ plane ] . dqcoeff , block ) ;
  vp9_xform_quant_dc ( x , plane , block , plane_bsize , tx_size ) ;
  args -> sse = x -> bsse [ ( plane << 2 ) + ( block >> ( tx_size << 1 ) ) ] << 4 ;
  args -> dist = args -> sse ;
  if ( ! x -> plane [ plane ] . eobs [ block ] ) args -> dist = args -> sse - ( ( coeff [ 0 ] * coeff [ 0 ] - ( coeff [ 0 ] - dqcoeff [ 0 ] ) * ( coeff [ 0 ] - dqcoeff [ 0 ] ) ) >> 2 ) ;
  }
```

## reveal_clean_1989_14626
- **IDs**: `reveal:train:1989` -> `reveal:train:14626` | **func**: `virtio_balloon_handle_output` | **project**: `debian` | **sim**: 0.9883 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:1989
+++ reveal:train:14626
@@ -3,11 +3,11 @@
  VirtQueueElement elem ;
  MemoryRegionSection section ;
  while ( virtqueue_pop ( vq , & elem ) ) {
  size_t offset = 0 ;
  uint32_t pfn ;
- while ( iov_to_buf ( elem . out_sg , elem . out_num , & pfn , offset , 4 ) == 4 ) {
+ while ( iov_to_buf ( elem . out_sg , elem . out_num , offset , & pfn , 4 ) == 4 ) {
  ram_addr_t pa ;
  ram_addr_t addr ;
  pa = ( ram_addr_t ) ldl_p ( & pfn ) << VIRTIO_BALLOON_PFN_SHIFT ;
  offset += 4 ;
  section = memory_region_find ( get_system_memory ( ) , pa , 1 ) ;
```

## reveal_clean_2001_4473
- **IDs**: `reveal:train:2001` -> `reveal:train:4473` | **func**: `jbig2_immediate_generic_region` | **project**: `debian` | **sim**: 0.9985 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (integer_type)
```diff
--- reveal:train:2001
+++ reveal:train:4473
@@ -1,11 +1,11 @@
 int jbig2_immediate_generic_region ( Jbig2Ctx * ctx , Jbig2Segment * segment , const byte * segment_data ) {
  Jbig2RegionSegmentInfo rsi ;
  byte seg_flags ;
  int8_t gbat [ 8 ] ;
  int offset ;
- int gbat_bytes = 0 ;
+ uint32_t gbat_bytes = 0 ;
  Jbig2GenericRegionParams params ;
  int code = 0 ;
  Jbig2Image * image = NULL ;
  Jbig2WordStream * ws = NULL ;
  Jbig2ArithState * as = NULL ;
```

## reveal_clean_2035_6461
- **IDs**: `reveal:train:2035` -> `reveal:train:6461` | **func**: `vp9_rc_get_second_pass_params` | **project**: `chrome` | **sim**: 0.9396 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (bounds_check)
```diff
--- reveal:train:2035
+++ reveal:train:6461
@@ -34,23 +34,19 @@
  }
  }
  return ;
  }
  vp9_clear_system_state ( ) ;
- if ( lc != NULL && twopass -> kf_intra_err_min == 0 ) {
- twopass -> kf_intra_err_min = KF_MB_INTRA_MIN * cpi -> common . MBs ;
- twopass -> gf_intra_err_min = GF_MB_INTRA_MIN * cpi -> common . MBs ;
- }
  if ( cpi -> oxcf . rc_mode == VPX_Q ) {
  twopass -> active_worst_quality = cpi -> oxcf . cq_level ;
  }
  else if ( cm -> current_video_frame == 0 || ( lc != NULL && lc -> current_video_frame_in_layer == 0 ) ) {
  const int section_target_bandwidth = ( int ) ( twopass -> bits_left / frames_left ) ;
  const int tmp_q = get_twopass_worst_quality ( cpi , & twopass -> total_left_stats , section_target_bandwidth ) ;
  twopass -> active_worst_quality = tmp_q ;
  rc -> ni_av_qi = tmp_q ;
- rc -> avg_q = vp9_convert_qindex_to_q ( tmp_q ) ;
+ rc -> avg_q = vp9_convert_qindex_to_q ( tmp_q , cm -> bit_depth ) ;
  }
  vp9_zero ( this_frame ) ;
  if ( EOF == input_stats ( twopass , & this_frame ) ) return ;
  this_frame_copy = this_frame ;
  if ( rc -> frames_to_key == 0 || ( cpi -> frame_flags & FRAMEFLAGS_KEY ) ) {
@@ -82,11 +78,18 @@
  if ( ! cm -> show_frame ) cpi -> allow_encode_breakout = ENCODE_BREAKOUT_DISABLED ;
  else cpi -> allow_encode_breakout = ENCODE_BREAKOUT_LIMITED ;
  }
  rc -> frames_till_gf_update_due = rc -> baseline_gf_interval ;
  if ( lc != NULL ) cpi -> refresh_golden_frame = 1 ;
+ # if ARF_STATS_OUTPUT {
+ FILE * fpfile ;
+ fpfile = fopen ( "arf.stt" , "a" ) ;
+ ++ arf_count ;
+ fprintf ( fpfile , "%10d %10d %10d %10ld\n" , cm -> current_video_frame , rc -> kf_boost , arf_count , rc -> gfu_boost ) ;
+ fclose ( fpfile ) ;
  }
+ # endif }
  configure_buffer_updates ( cpi ) ;
  target_rate = gf_group -> bit_allocation [ gf_group -> index ] ;
  if ( cpi -> common . frame_type == KEY_FRAME ) target_rate = vp9_rc_clamp_iframe_target_size ( cpi , target_rate ) ;
  else target_rate = vp9_rc_clamp_pframe_target_size ( cpi , target_rate ) ;
  rc -> base_frame_target = target_rate ;
```

## reveal_clean_2056_551
- **IDs**: `reveal:train:2056` -> `reveal:train:551` | **func**: `vmport_ioport_read` | **project**: `debian` | **sim**: 0.8963 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:2056
+++ reveal:train:551
@@ -1,11 +1,13 @@
 static uint64_t vmport_ioport_read ( void * opaque , hwaddr addr , unsigned size ) {
  VMPortState * s = opaque ;
- CPUX86State * env = cpu_single_env ;
+ CPUState * cs = current_cpu ;
+ X86CPU * cpu = X86_CPU ( cs ) ;
+ CPUX86State * env = & cpu -> env ;
  unsigned char command ;
  uint32_t eax ;
- cpu_synchronize_state ( CPU ( x86_env_get_cpu ( env ) ) ) ;
+ cpu_synchronize_state ( cs ) ;
  eax = env -> regs [ R_EAX ] ;
  if ( eax != VMPORT_MAGIC ) return eax ;
  command = env -> regs [ R_ECX ] ;
  if ( command >= VMPORT_ENTRIES ) return eax ;
  if ( ! s -> func [ command ] ) {
```

## reveal_clean_2060_10420
- **IDs**: `reveal:train:2060` -> `reveal:train:10420` | **func**: `vp9_idct8x8_12_add_c` | **project**: `chrome` | **sim**: 0.977 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct8x8_12_add_c ( const int16_t * input , uint8_t * dest , int stride )`
- **after_sig**: `void vp9_idct8x8_12_add_c ( const tran_low_t * input , uint8_t * dest , int stride )`
```diff
--- reveal:train:2060
+++ reveal:train:10420
@@ -1,12 +1,12 @@
-void vp9_idct8x8_12_add_c ( const int16_t * input , uint8_t * dest , int stride ) {
- int16_t out [ 8 * 8 ] = {
+void vp9_idct8x8_12_add_c ( const tran_low_t * input , uint8_t * dest , int stride ) {
+ tran_low_t out [ 8 * 8 ] = {
  0 }
  ;
- int16_t * outptr = out ;
+ tran_low_t * outptr = out ;
  int i , j ;
- int16_t temp_in [ 8 ] , temp_out [ 8 ] ;
+ tran_low_t temp_in [ 8 ] , temp_out [ 8 ] ;
  for ( i = 0 ;
  i < 4 ;
  ++ i ) {
  idct8 ( input , outptr ) ;
  input += 8 ;
```

## reveal_clean_2085_11289
- **IDs**: `reveal:train:2085` -> `reveal:train:11289` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9364 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:2085
+++ reveal:train:11289
@@ -8,12 +8,11 @@
  if ( avpkt -> size < 0x86 ) {
  av_log ( avctx , AV_LOG_ERROR , "Packet is too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  bytestream2_init ( & a -> buffer , avpkt -> data , avpkt -> size ) ;
- p -> reference = 3 ;
- if ( ( ret = avctx -> reget_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , p ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  outdata = a -> pic . data [ 0 ] ;
  bytestream2_skip ( & a -> buffer , 4 ) ;
@@ -29,9 +28,9 @@
  if ( pal ) {
  a -> pic . palette_has_changed = 1 ;
  memcpy ( a -> pal , pal , AVPALETTE_SIZE ) ;
  }
  memcpy ( a -> pic . data [ 1 ] , a -> pal , AVPALETTE_SIZE ) ;
+ if ( ( ret = av_frame_ref ( data , & a -> pic ) ) < 0 ) return ret ;
  * got_frame = 1 ;
- * ( AVFrame * ) data = a -> pic ;
  return avpkt -> size ;
  }
```

## reveal_clean_2119_2495
- **IDs**: `reveal:train:2119` -> `reveal:train:2495` | **func**: `com_delimiter` | **project**: `debian` | **sim**: 0.9912 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:2119
+++ reveal:train:2495
@@ -1,9 +1,9 @@
 static int com_delimiter ( String * buffer __attribute__ ( ( unused ) ) , char * line ) {
  char buff [ 256 ] , * tmp ;
  strmake_buf ( buff , line ) ;
- tmp = get_arg ( buff , 0 ) ;
+ tmp = get_arg ( buff , GET ) ;
  if ( ! tmp || ! * tmp ) {
  put_info ( "DELIMITER must be followed by a 'delimiter' character or string" , INFO_ERROR ) ;
  return 0 ;
  }
  else {
```

## reveal_clean_2153_4680
- **IDs**: `reveal:train:2153` -> `reveal:train:4680` | **func**: `ossl_asn1_decode0` | **project**: `debian` | **sim**: 0.9977 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:2153
+++ reveal:train:4680
@@ -28,11 +28,11 @@
  rb_yield ( arg ) ;
  }
  if ( j & V_ASN1_CONSTRUCTED ) {
  * pp += hlen ;
  off += hlen ;
- asn1data = int_ossl_asn1_decode0_cons ( pp , length , len , & off , depth , yield , j , tag , tag_class , & inner_read ) ;
+ asn1data = int_ossl_asn1_decode0_cons ( pp , length - hlen , len , & off , depth , yield , j , tag , tag_class , & inner_read ) ;
  inner_read += hlen ;
  }
  else {
  if ( ( j & 0x01 ) && ( len == 0 ) ) ossl_raise ( eASN1Error , "Infinite length for primitive value" ) ;
  asn1data = int_ossl_asn1_decode0_prim ( pp , len , hlen , tag , tag_class , & inner_read ) ;
```

## reveal_clean_2171_17608
- **IDs**: `reveal:train:2171` -> `reveal:train:17608` | **func**: `temporal_filter_predictors_mb_c` | **project**: `chrome` | **sim**: 0.9957 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:2171
+++ reveal:train:17608
@@ -1,11 +1,11 @@
 static void temporal_filter_predictors_mb_c ( MACROBLOCKD * xd , uint8_t * y_mb_ptr , uint8_t * u_mb_ptr , uint8_t * v_mb_ptr , int stride , int uv_block_width , int uv_block_height , int mv_row , int mv_col , uint8_t * pred , struct scale_factors * scale , int x , int y ) {
  const int which_mv = 0 ;
  const MV mv = {
  mv_row , mv_col }
  ;
- const InterpKernel * const kernel = vp9_get_interp_kernel ( xd -> mi [ 0 ] -> mbmi . interp_filter ) ;
+ const InterpKernel * const kernel = vp9_get_interp_kernel ( xd -> mi [ 0 ] . src_mi -> mbmi . interp_filter ) ;
  enum mv_precision mv_precision_uv ;
  int uv_stride ;
  if ( uv_block_width == 8 ) {
  uv_stride = ( stride + 1 ) >> 1 ;
  mv_precision_uv = MV_PRECISION_Q4 ;
```

## reveal_clean_2175_5650
- **IDs**: `reveal:train:2175` -> `reveal:train:5650` | **func**: `do_uncompress` | **project**: `debian` | **sim**: 0.9727 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:2175
+++ reveal:train:5650
@@ -1,8 +1,9 @@
 static int do_uncompress ( compress_filter_context_t * zfx , z_stream * zs , IOBUF a , size_t * ret_len ) {
  int zrc ;
  int rc = 0 ;
+ int leave = 0 ;
  size_t n ;
  int nread , count ;
  int refill = ! zs -> avail_in ;
  if ( DBG_FILTER ) log_debug ( "begin inflate: avail_in=%u, avail_out=%u, inbuf=%u\n" , ( unsigned ) zs -> avail_in , ( unsigned ) zs -> avail_out , ( unsigned ) zfx -> inbufsize ) ;
  do {
@@ -12,14 +13,15 @@
  # else zs -> next_in = ( Bytef * ) zfx -> inbuf ;
  # endif count = zfx -> inbufsize - n ;
  nread = iobuf_read ( a , zfx -> inbuf + n , count ) ;
  if ( nread == - 1 ) nread = 0 ;
  n += nread ;
- if ( nread < count && zfx -> algo == 1 ) {
+ if ( nread < count && zfx -> algo == 1 && zfx -> algo1hack < 4 ) {
  * ( zfx -> inbuf + n ) = 0xFF ;
- zfx -> algo1hack = 1 ;
+ zfx -> algo1hack ++ ;
  n ++ ;
+ leave = 1 ;
  }
  zs -> avail_in = n ;
  }
  refill = 1 ;
  if ( DBG_FILTER ) log_debug ( "enter inflate: avail_in=%u, avail_out=%u\n" , ( unsigned ) zs -> avail_in , ( unsigned ) zs -> avail_out ) ;
@@ -30,10 +32,10 @@
  else if ( zrc != Z_OK && zrc != Z_BUF_ERROR ) {
  if ( zs -> msg ) log_fatal ( "zlib inflate problem: %s\n" , zs -> msg ) ;
  else log_fatal ( "zlib inflate problem: rc=%d\n" , zrc ) ;
  }
  }
- while ( zs -> avail_out && zrc != Z_STREAM_END && zrc != Z_BUF_ERROR ) ;
+ while ( zs -> avail_out && zrc != Z_STREAM_END && zrc != Z_BUF_ERROR && ! leave ) ;
  * ret_len = zfx -> outbufsize - zs -> avail_out ;
  if ( DBG_FILTER ) log_debug ( "do_uncompress: returning %u bytes\n" , ( unsigned ) * ret_len ) ;
  return rc ;
  }
```

## reveal_clean_2228_14653
- **IDs**: `reveal:train:2228` -> `reveal:train:14653` | **func**: `kq_init` | **project**: `chrome` | **sim**: 0.9704 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (zero_init)
```diff
--- reveal:train:2228
+++ reveal:train:14653
@@ -25,10 +25,11 @@
  for ( i = 0 ;
  i < NSIG ;
  ++ i ) {
  TAILQ_INIT ( & kqueueop -> evsigevents [ i ] ) ;
  }
+ memset ( & kqueueop -> changes [ 0 ] , 0 , sizeof kqueueop -> changes [ 0 ] ) ;
  kqueueop -> changes [ 0 ] . ident = - 1 ;
  kqueueop -> changes [ 0 ] . filter = EVFILT_READ ;
  kqueueop -> changes [ 0 ] . flags = EV_ADD ;
  if ( kevent ( kq , kqueueop -> changes , 1 , kqueueop -> events , NEVENT , NULL ) != 1 || kqueueop -> events [ 0 ] . ident != - 1 || kqueueop -> events [ 0 ] . flags != EV_ERROR ) {
  event_warn ( "%s: detected broken kqueue;
```

## reveal_clean_2295_5529
- **IDs**: `reveal:train:2295` -> `reveal:train:5529` | **func**: `ipvideo_decode_block_opcode_0xA_16` | **project**: `debian` | **sim**: 0.9946 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xA_16 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xA_16 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:2295
+++ reveal:train:5529
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xA_16 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xA_16 ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  uint16_t P [ 8 ] ;
  int flags = 0 ;
  uint16_t * pixel_ptr = ( uint16_t * ) s -> pixel_ptr ;
  for ( x = 0 ;
```

## reveal_clean_2329_17113
- **IDs**: `reveal:train:2329` -> `reveal:train:17113` | **func**: `encode_block_intra` | **project**: `chrome` | **sim**: 0.9955 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:2329
+++ reveal:train:17113
@@ -1,15 +1,15 @@
 static void encode_block_intra ( int plane , int block , BLOCK_SIZE plane_bsize , TX_SIZE tx_size , void * arg ) {
  struct encode_b_args * const args = arg ;
  MACROBLOCK * const x = args -> x ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  struct macroblock_plane * const p = & x -> plane [ plane ] ;
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- int16_t * coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
- int16_t * qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
- int16_t * dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
+ tran_low_t * qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
+ tran_low_t * dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  const scan_order * scan_order ;
  TX_TYPE tx_type ;
  PREDICTION_MODE mode ;
  const int bwl = b_width_log2 ( plane_bsize ) ;
  const int diff_stride = 4 * ( 1 << bwl ) ;
@@ -56,11 +56,11 @@
  }
  if ( ! x -> skip_encode && * eob ) vp9_iht8x8_add ( tx_type , dqcoeff , dst , dst_stride , * eob ) ;
  break ;
  case TX_4X4 : tx_type = get_tx_type_4x4 ( pd -> plane_type , xd , block ) ;
  scan_order = & vp9_scan_orders [ TX_4X4 ] [ tx_type ] ;
- mode = plane == 0 ? get_y_mode ( xd -> mi [ 0 ] , block ) : mbmi -> uv_mode ;
+ mode = plane == 0 ? get_y_mode ( xd -> mi [ 0 ] . src_mi , block ) : mbmi -> uv_mode ;
  vp9_predict_intra_block ( xd , block , bwl , TX_4X4 , mode , x -> skip_encode ? src : dst , x -> skip_encode ? src_stride : dst_stride , dst , dst_stride , i , j , plane ) ;
  if ( ! x -> skip_recode ) {
  vp9_subtract_block ( 4 , 4 , src_diff , diff_stride , src , src_stride , dst , dst_stride ) ;
  if ( tx_type != DCT_DCT ) vp9_fht4x4 ( src_diff , coeff , diff_stride , tx_type ) ;
  else x -> fwd_txm4x4 ( src_diff , coeff , diff_stride ) ;
```

## reveal_clean_2349_10395
- **IDs**: `reveal:train:2349` -> `reveal:train:10395` | **func**: `mode` | **project**: `debian` | **sim**: 0.9971 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:2349
+++ reveal:train:10395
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
@@ -507,12 +511,16 @@
  case EVP_CTRL_AEAD_TLS1_AAD : if ( arg != EVP_AEAD_TLS1_AAD_LEN ) return 0 ;
  memcpy ( EVP_CIPHER_CTX_buf_noconst ( c ) , ptr , arg ) ;
  cctx -> tls_aad_len = arg ;
  {
  uint16_t len = EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] << 8 | EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] ;
+ if ( len < EVP_CCM_TLS_EXPLICIT_IV_LEN ) return 0 ;
  len -= EVP_CCM_TLS_EXPLICIT_IV_LEN ;
- if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) len -= cctx -> M ;
+ if ( ! EVP_CIPHER_CTX_encrypting ( c ) ) {
+ if ( len < cctx -> M ) return 0 ;
+ len -= cctx -> M ;
+ }
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 2 ] = len >> 8 ;
  EVP_CIPHER_CTX_buf_noconst ( c ) [ arg - 1 ] = len & 0xff ;
  }
  return cctx -> M ;
  case EVP_CTRL_CCM_SET_IV_FIXED : if ( arg != EVP_CCM_TLS_FIXED_IV_LEN ) return 0 ;
```

## reveal_clean_2373_16961
- **IDs**: `reveal:train:2373` -> `reveal:train:16961` | **func**: `event_base_priority_init` | **project**: `chrome` | **sim**: 0.9666 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:2373
+++ reveal:train:16961
@@ -1,9 +1,10 @@
 int event_base_priority_init ( struct event_base * base , int npriorities ) {
  int i ;
  if ( base -> event_count_active ) return ( - 1 ) ;
- if ( base -> nactivequeues && npriorities != base -> nactivequeues ) {
+ if ( npriorities == base -> nactivequeues ) return ( 0 ) ;
+ if ( base -> nactivequeues ) {
  for ( i = 0 ;
  i < base -> nactivequeues ;
  ++ i ) {
  free ( base -> activequeues [ i ] ) ;
  }
```

## reveal_clean_2377_9628
- **IDs**: `reveal:train:2377` -> `reveal:train:9628` | **func**: `_UTF16BEGetName` | **project**: `chrome` | **sim**: 0.9851 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static const char * _UTF16BEGetName ( const UConverter * cnv )`
- **after_sig**: `static const char * U_CALLCONV _UTF16BEGetName ( const UConverter * cnv )`
```diff
--- reveal:train:2377
+++ reveal:train:9628
@@ -1,6 +1,6 @@
-static const char * _UTF16BEGetName ( const UConverter * cnv ) {
+static const char * U_CALLCONV _UTF16BEGetName ( const UConverter * cnv ) {
  if ( UCNV_GET_VERSION ( cnv ) == 0 ) {
  return "UTF-16BE" ;
  }
  else {
  return "UTF-16BE,version=1" ;
```

## reveal_clean_2385_11000
- **IDs**: `reveal:train:2385` -> `reveal:train:11000` | **func**: `record_recent_object` | **project**: `debian` | **sim**: 0.8857 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `static void record_recent_object ( struct object * obj , const struct name_path * path , const char * last , void * data )`
- **after_sig**: `static void record_recent_object ( struct object * obj , const char * name , void * data )`
```diff
--- reveal:train:2385
+++ reveal:train:11000
@@ -1,3 +1,3 @@
-static void record_recent_object ( struct object * obj , const struct name_path * path , const char * last , void * data ) {
+static void record_recent_object ( struct object * obj , const char * name , void * data ) {
  sha1_array_append ( & recent_objects , obj -> oid . hash ) ;
  }
```

## reveal_clean_2401_16981
- **IDs**: `reveal:train:2401` -> `reveal:train:16981` | **func**: `_HZ_WriteSub` | **project**: `chrome` | **sim**: 0.9955 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _HZ_WriteSub ( UConverterFromUnicodeArgs * args , int32_t offsetIndex , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV _HZ_WriteSub ( UConverterFromUnicodeArgs * args , int32_t offsetIndex , UErrorCode * err )`
```diff
--- reveal:train:2401
+++ reveal:train:16981
@@ -1,6 +1,6 @@
-static void _HZ_WriteSub ( UConverterFromUnicodeArgs * args , int32_t offsetIndex , UErrorCode * err ) {
+static void U_CALLCONV _HZ_WriteSub ( UConverterFromUnicodeArgs * args , int32_t offsetIndex , UErrorCode * err ) {
  UConverter * cnv = args -> converter ;
  UConverterDataHZ * convData = ( UConverterDataHZ * ) cnv -> extraInfo ;
  char * p ;
  char buffer [ 4 ] ;
  p = buffer ;
```

## reveal_clean_2443_17588
- **IDs**: `reveal:train:2443` -> `reveal:train:17588` | **func**: `connectDatabase` | **project**: `debian` | **sim**: 0.9869 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:2443
+++ reveal:train:17588
@@ -23,18 +23,18 @@
  exit_nicely ( 1 ) ;
  }
  for ( conn_opt = conn_opts ;
  conn_opt -> keyword != NULL ;
  conn_opt ++ ) {
- if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' ) argcount ++ ;
+ if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' && strcmp ( conn_opt -> keyword , "dbname" ) != 0 ) argcount ++ ;
  }
  keywords = pg_malloc0 ( ( argcount + 1 ) * sizeof ( * keywords ) ) ;
  values = pg_malloc0 ( ( argcount + 1 ) * sizeof ( * values ) ) ;
  for ( conn_opt = conn_opts ;
  conn_opt -> keyword != NULL ;
  conn_opt ++ ) {
- if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' ) {
+ if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' && strcmp ( conn_opt -> keyword , "dbname" ) != 0 ) {
  keywords [ i ] = conn_opt -> keyword ;
  values [ i ] = conn_opt -> val ;
  i ++ ;
  }
  }
```

## reveal_clean_2460_323
- **IDs**: `reveal:train:2460` -> `reveal:train:323` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9507 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:2460
+++ reveal:train:323
@@ -1,21 +1,19 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  int field , ret ;
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  const uint8_t * buf = avpkt -> data ;
  const uint8_t * buf_end = buf + avpkt -> size ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
  if ( avpkt -> size < avctx -> width * 2 * avctx -> height + 4 + 2 * 8 ) {
  av_log ( avctx , AV_LOG_ERROR , "Packet is too small.\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  if ( bytestream_get_le32 ( & buf ) != MKTAG ( 'F' , 'R' , 'W' , '1' ) ) {
  av_log ( avctx , AV_LOG_ERROR , "incorrect marker\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
- pic -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , pic ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , pic , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  pic -> pict_type = AV_PICTURE_TYPE_I ;
  pic -> key_frame = 1 ;
@@ -48,8 +46,7 @@
  dst += pic -> linesize [ 0 ] << 1 ;
  }
  buf += field_size - min_field_size ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * pic ;
  return avpkt -> size ;
  }
```

## reveal_clean_2505_18079
- **IDs**: `reveal:train:2505` -> `reveal:train:18079` | **func**: `get_sb_partition_size_range` | **project**: `chrome` | **sim**: 0.9891 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void get_sb_partition_size_range ( MACROBLOCKD * xd , MODE_INFO * * mi_8x8 , BLOCK_SIZE * min_block_size , BLOCK_SIZE * max_block_size , int bs_hist [ BLOCK_SIZES ] )`
- **after_sig**: `static void get_sb_partition_size_range ( MACROBLOCKD * xd , MODE_INFO * mi_8x8 , BLOCK_SIZE * min_block_size , BLOCK_SIZE * max_block_size , int bs_hist [ BLOCK_SIZES ] )`
```diff
--- reveal:train:2505
+++ reveal:train:18079
@@ -1,17 +1,17 @@
-static void get_sb_partition_size_range ( MACROBLOCKD * xd , MODE_INFO * * mi_8x8 , BLOCK_SIZE * min_block_size , BLOCK_SIZE * max_block_size , int bs_hist [ BLOCK_SIZES ] ) {
+static void get_sb_partition_size_range ( MACROBLOCKD * xd , MODE_INFO * mi_8x8 , BLOCK_SIZE * min_block_size , BLOCK_SIZE * max_block_size , int bs_hist [ BLOCK_SIZES ] ) {
  int sb_width_in_blocks = MI_BLOCK_SIZE ;
  int sb_height_in_blocks = MI_BLOCK_SIZE ;
  int i , j ;
  int index = 0 ;
  for ( i = 0 ;
  i < sb_height_in_blocks ;
  ++ i ) {
  for ( j = 0 ;
  j < sb_width_in_blocks ;
  ++ j ) {
- MODE_INFO * mi = mi_8x8 [ index + j ] ;
+ MODE_INFO * mi = mi_8x8 [ index + j ] . src_mi ;
  BLOCK_SIZE sb_type = mi ? mi -> mbmi . sb_type : 0 ;
  bs_hist [ sb_type ] ++ ;
  * min_block_size = MIN ( * min_block_size , sb_type ) ;
  * max_block_size = MAX ( * max_block_size , sb_type ) ;
  }
```

## reveal_clean_2506_4146
- **IDs**: `reveal:train:2506` -> `reveal:train:4146` | **func**: `gsm_decode_frame` | **project**: `debian` | **sim**: 0.9956 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:2506
+++ reveal:train:4146
@@ -8,11 +8,11 @@
  if ( buf_size < avctx -> block_align ) {
  av_log ( avctx , AV_LOG_ERROR , "Packet is too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = avctx -> frame_size ;
- if ( ( res = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( res = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return res ;
  }
  samples = ( int16_t * ) frame -> data [ 0 ] ;
  switch ( avctx -> codec_id ) {
```

## reveal_clean_2513_9267
- **IDs**: `reveal:train:2513` -> `reveal:train:9267` | **func**: `ipvideo_decode_block_opcode_0x6` | **project**: `debian` | **sim**: 0.9231 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x6 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x6 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:2513
+++ reveal:train:9267
@@ -1,4 +1,4 @@
-static int ipvideo_decode_block_opcode_0x6 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x6 ( IpvideoContext * s , AVFrame * frame ) {
  av_log ( s -> avctx , AV_LOG_ERROR , " Interplay video: Help! Mystery opcode 0x6 seen\n" ) ;
  return 0 ;
  }
```

## reveal_clean_2562_15028
- **IDs**: `reveal:train:2562` -> `reveal:train:15028` | **func**: `ff_h263_pred_motion` | **project**: `debian` | **sim**: 0.998 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:2562
+++ reveal:train:15028
@@ -3,11 +3,11 @@
  int16_t * A , * B , * C , ( * mot_val ) [ 2 ] ;
  static const int off [ 4 ] = {
  2 , 1 , 1 , - 1 }
  ;
  wrap = s -> b8_stride ;
- mot_val = s -> current_picture . f . motion_val [ dir ] + s -> block_index [ block ] ;
+ mot_val = s -> current_picture . motion_val [ dir ] + s -> block_index [ block ] ;
  A = mot_val [ - 1 ] ;
  if ( s -> first_slice_line && block < 3 ) {
  if ( block == 0 ) {
  if ( s -> mb_x == s -> resync_mb_x ) {
  * px = * py = 0 ;
```

## reveal_clean_2567_6295
- **IDs**: `reveal:train:2567` -> `reveal:train:6295` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9503 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:2567
+++ reveal:train:6295
@@ -1,18 +1,18 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  JvContext * s = avctx -> priv_data ;
  int buf_size = avpkt -> size ;
  const uint8_t * buf = avpkt -> data ;
  const uint8_t * buf_end = buf + buf_size ;
- int video_size , video_type , i , j ;
+ int video_size , video_type , i , j , ret ;
  video_size = AV_RL32 ( buf ) ;
  video_type = buf [ 4 ] ;
  buf += 5 ;
  if ( video_size ) {
- if ( avctx -> reget_buffer ( avctx , & s -> frame ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
- return - 1 ;
+ return ret ;
  }
  if ( video_type == 0 || video_type == 1 ) {
  GetBitContext gb ;
  init_get_bits ( & gb , buf , 8 * FFMIN ( video_size , buf_end - buf ) ) ;
  for ( j = 0 ;
@@ -48,10 +48,10 @@
  s -> frame . key_frame = 1 ;
  s -> frame . pict_type = AV_PICTURE_TYPE_I ;
  s -> frame . palette_has_changed = s -> palette_has_changed ;
  s -> palette_has_changed = 0 ;
  memcpy ( s -> frame . data [ 1 ] , s -> palette , AVPALETTE_SIZE ) ;
+ if ( ( ret = av_frame_ref ( data , & s -> frame ) ) < 0 ) return ret ;
  * got_frame = 1 ;
- * ( AVFrame * ) data = s -> frame ;
  }
  return buf_size ;
  }
```

## reveal_clean_2585_10440
- **IDs**: `reveal:train:2585` -> `reveal:train:10440` | **func**: `svq1_encode_plane` | **project**: `debian` | **sim**: 0.9991 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:2585
+++ reveal:train:10440
@@ -38,12 +38,12 @@
  }
  s -> m . mb_type = s -> mb_type ;
  s -> m . current_picture . mb_mean = ( uint8_t * ) s -> dummy ;
  s -> m . current_picture . mb_var = ( uint16_t * ) s -> dummy ;
  s -> m . current_picture . mc_mb_var = ( uint16_t * ) s -> dummy ;
- s -> m . current_picture . f . mb_type = s -> dummy ;
- s -> m . current_picture . f . motion_val [ 0 ] = s -> motion_val8 [ plane ] + 2 ;
+ s -> m . current_picture . mb_type = s -> dummy ;
+ s -> m . current_picture . motion_val [ 0 ] = s -> motion_val8 [ plane ] + 2 ;
  s -> m . p_mv_table = s -> motion_val16 [ plane ] + s -> m . mb_stride + 1 ;
  s -> m . dsp = s -> dsp ;
  ff_init_me ( & s -> m ) ;
  s -> m . me . dia_size = s -> avctx -> dia_size ;
  s -> m . first_slice_line = 1 ;
```
