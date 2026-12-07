# ReVeal Stage 1 Candidates — Batch 17/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_13044_8666
- **IDs**: `reveal:train:13044` -> `reveal:train:8666` | **func**: `process_tree` | **project**: `debian` | **sim**: 0.875 | **n_edits**: 6 | **sig_changed**: True | **old_acc**: False (call_removed)
- **before_sig**: `static struct object_list * * process_tree ( struct tree * tree , struct object_list * * p , struct name_path * path , const char * name )`
- **after_sig**: `static struct object_list * * process_tree ( struct tree * tree , struct object_list * * p )`
```diff
--- reveal:train:13044
+++ reveal:train:8666
@@ -1,24 +1,19 @@
-static struct object_list * * process_tree ( struct tree * tree , struct object_list * * p , struct name_path * path , const char * name ) {
+static struct object_list * * process_tree ( struct tree * tree , struct object_list * * p ) {
  struct object * obj = & tree -> object ;
  struct tree_desc desc ;
  struct name_entry entry ;
- struct name_path me ;
  obj -> flags |= LOCAL ;
  if ( obj -> flags & ( UNINTERESTING | SEEN ) ) return p ;
  if ( parse_tree ( tree ) < 0 ) die ( "bad tree object %s" , oid_to_hex ( & obj -> oid ) ) ;
  obj -> flags |= SEEN ;
- name = xstrdup ( name ) ;
  p = add_one_object ( obj , p ) ;
- me . up = path ;
- me . elem = name ;
- me . elem_len = strlen ( name ) ;
  init_tree_desc ( & desc , tree -> buffer , tree -> size ) ;
  while ( tree_entry ( & desc , & entry ) ) switch ( object_type ( entry . mode ) ) {
- case OBJ_TREE : p = process_tree ( lookup_tree ( entry . sha1 ) , p , & me , name ) ;
+ case OBJ_TREE : p = process_tree ( lookup_tree ( entry . sha1 ) , p ) ;
  break ;
- case OBJ_BLOB : p = process_blob ( lookup_blob ( entry . sha1 ) , p , & me , name ) ;
+ case OBJ_BLOB : p = process_blob ( lookup_blob ( entry . sha1 ) , p ) ;
  break ;
  default : break ;
  }
  free_tree_buffer ( tree ) ;
  return p ;
```

## reveal_clean_13161_17984
- **IDs**: `reveal:train:13161` -> `reveal:train:17984` | **func**: `xmlHashCopy` | **project**: `chrome` | **sim**: 0.9674 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:13161
+++ reveal:train:17984
@@ -4,10 +4,11 @@
  xmlHashEntryPtr next ;
  xmlHashTablePtr ret ;
  if ( table == NULL ) return ( NULL ) ;
  if ( f == NULL ) return ( NULL ) ;
  ret = xmlHashCreate ( table -> size ) ;
+ if ( ret == NULL ) return ( NULL ) ;
  if ( table -> table ) {
  for ( i = 0 ;
  i < table -> size ;
  i ++ ) {
  if ( table -> table [ i ] . valid == 0 ) continue ;
```

## reveal_clean_13167_2407
- **IDs**: `reveal:train:13167` -> `reveal:train:2407` | **func**: `read_gab2_sub` | **project**: `debian` | **sim**: 0.9753 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13167
+++ reveal:train:2407
@@ -22,10 +22,11 @@
  if ( ! pd . buf ) goto error ;
  memcpy ( pd . buf , pb -> buf_ptr , size ) ;
  sub_demuxer = av_probe_input_format2 ( & pd , 1 , & score ) ;
  av_freep ( & pd . buf ) ;
  if ( ! sub_demuxer ) goto error ;
+ if ( strcmp ( sub_demuxer -> name , "srt" ) && strcmp ( sub_demuxer -> name , "ass" ) ) goto error ;
  if ( ! ( ast -> sub_ctx = avformat_alloc_context ( ) ) ) goto error ;
  ast -> sub_ctx -> pb = pb ;
  if ( ff_copy_whiteblacklists ( ast -> sub_ctx , s ) < 0 ) goto error ;
  if ( ! avformat_open_input ( & ast -> sub_ctx , "" , sub_demuxer , NULL ) ) {
  if ( ast -> sub_ctx -> nb_streams != 1 ) goto error ;
```

## reveal_clean_13173_17851
- **IDs**: `reveal:train:13173` -> `reveal:train:17851` | **func**: `ptx_decode_frame` | **project**: `debian` | **sim**: 0.943 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13173
+++ reveal:train:17851
@@ -1,11 +1,9 @@
 static int ptx_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  const uint8_t * buf = avpkt -> data ;
  const uint8_t * buf_end = avpkt -> data + avpkt -> size ;
- PTXContext * const s = avctx -> priv_data ;
- AVFrame * picture = data ;
- AVFrame * const p = & s -> picture ;
+ AVFrame * const p = data ;
  unsigned int offset , w , h , y , stride , bytes_per_pixel ;
  int ret ;
  uint8_t * ptr ;
  if ( buf_end - buf < 14 ) return AVERROR_INVALIDDATA ;
  offset = AV_RL16 ( buf ) ;
@@ -18,14 +16,13 @@
  }
  avctx -> pix_fmt = AV_PIX_FMT_RGB555 ;
  if ( buf_end - buf < offset ) return AVERROR_INVALIDDATA ;
  if ( offset != 0x2c ) av_log_ask_for_sample ( avctx , "offset != 0x2c\n" ) ;
  buf += offset ;
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
  if ( ( ret = av_image_check_size ( w , h , 0 , avctx ) ) < 0 ) return ret ;
  if ( w != avctx -> width || h != avctx -> height ) avcodec_set_dimensions ( avctx , w , h ) ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  p -> pict_type = AV_PICTURE_TYPE_I ;
  ptr = p -> data [ 0 ] ;
@@ -39,11 +36,10 @@
  x += bytes_per_pixel ) AV_WN16 ( ptr + x , AV_RL16 ( buf + x ) ) ;
  # else memcpy ( ptr , buf , w * bytes_per_pixel ) ;
  # endif ptr += stride ;
  buf += w * bytes_per_pixel ;
  }
- * picture = s -> picture ;
  * got_frame = 1 ;
  if ( y < h ) {
  av_log ( avctx , AV_LOG_WARNING , "incomplete packet\n" ) ;
  return avpkt -> size ;
  }
```

## reveal_clean_13174_2357
- **IDs**: `reveal:train:13174` -> `reveal:train:2357` | **func**: `_setup_resv_limits` | **project**: `debian` | **sim**: 0.9781 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13174
+++ reveal:train:2357
@@ -31,15 +31,13 @@
  xstrcat ( * cols , ", flags" ) ;
  xstrfmtcat ( * vals , ", %u" , resv -> flags ) ;
  xstrfmtcat ( * extra , ", flags=%u" , resv -> flags ) ;
  }
  if ( resv -> name ) {
- char * tmp_char = slurm_add_slash_to_quotes ( resv -> name ) ;
  xstrcat ( * cols , ", resv_name" ) ;
- xstrfmtcat ( * vals , ", '%s'" , tmp_char ) ;
- xstrfmtcat ( * extra , ", resv_name='%s'" , tmp_char ) ;
- xfree ( tmp_char ) ;
+ xstrfmtcat ( * vals , ", '%s'" , resv -> name ) ;
+ xstrfmtcat ( * extra , ", resv_name='%s'" , resv -> name ) ;
  }
  if ( resv -> nodes ) {
  xstrcat ( * cols , ", nodelist" ) ;
  xstrfmtcat ( * vals , ", '%s'" , resv -> nodes ) ;
  xstrfmtcat ( * extra , ", nodelist='%s'" , resv -> nodes ) ;
```

## reveal_clean_13184_14361
- **IDs**: `reveal:train:13184` -> `reveal:train:14361` | **func**: `libspeex_decode_frame` | **project**: `debian` | **sim**: 0.9958 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:13184
+++ reveal:train:14361
@@ -4,11 +4,11 @@
  LibSpeexContext * s = avctx -> priv_data ;
  AVFrame * frame = data ;
  int16_t * output ;
  int ret , consumed = 0 ;
  frame -> nb_samples = s -> frame_size ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  output = ( int16_t * ) frame -> data [ 0 ] ;
  if ( speex_bits_remaining ( & s -> bits ) < 5 || speex_bits_peek_unsigned ( & s -> bits , 5 ) == 0x1F ) {
```

## reveal_clean_13200_13033
- **IDs**: `reveal:train:13200` -> `reveal:train:13033` | **func**: `restore_toc_entry` | **project**: `debian` | **sim**: 0.976 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:13200
+++ reveal:train:13033
@@ -28,13 +28,17 @@
  if ( is_parallel ) status = WORKER_CREATE_DONE ;
  else mark_create_done ( AH , te ) ;
  }
  }
  if ( strcmp ( te -> desc , "DATABASE" ) == 0 ) {
+ PQExpBufferData connstr ;
+ initPQExpBuffer ( & connstr ) ;
+ appendPQExpBufferStr ( & connstr , "dbname=" ) ;
+ appendConnStrVal ( & connstr , te -> tag ) ;
  ahlog ( AH , 1 , "connecting to new database \"%s\"\n" , te -> tag ) ;
  _reconnectToDB ( AH , te -> tag ) ;
- ropt -> dbname = pg_strdup ( te -> tag ) ;
+ ropt -> dbname = connstr . data ;
  }
  }
  if ( ( reqs & REQ_DATA ) != 0 ) {
  if ( te -> hadDumper ) {
  if ( AH -> PrintTocDataPtr != NULL ) {
```

## reveal_clean_13221_14736
- **IDs**: `reveal:train:13221` -> `reveal:train:14736` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9384 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13221
+++ reveal:train:14736
@@ -1,18 +1,16 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  int h , w , ret ;
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  const uint32_t * src = ( const uint32_t * ) avpkt -> data ;
  int aligned_width = FFALIGN ( avctx -> width , 64 ) ;
  uint8_t * dst_line ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
  if ( avpkt -> size < 4 * aligned_width * avctx -> height ) {
  av_log ( avctx , AV_LOG_ERROR , "packet too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
- pic -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , pic ) ) < 0 ) return ret ;
+ if ( ( ret = ff_get_buffer ( avctx , pic , 0 ) ) < 0 ) return ret ;
  pic -> pict_type = AV_PICTURE_TYPE_I ;
  pic -> key_frame = 1 ;
  dst_line = pic -> data [ 0 ] ;
  for ( h = 0 ;
  h < avctx -> height ;
@@ -39,8 +37,7 @@
  }
  src += aligned_width - avctx -> width ;
  dst_line += pic -> linesize [ 0 ] ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * avctx -> coded_frame ;
  return avpkt -> size ;
  }
```

## reveal_clean_13236_10986
- **IDs**: `reveal:train:13236` -> `reveal:train:10986` | **func**: `rtp_packetize_xiph_config` | **project**: `debian` | **sim**: 0.9735 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (resource_release)
```diff
--- reveal:train:13236
+++ reveal:train:10986
@@ -5,17 +5,19 @@
  start += sizeof ( "configuration=" ) - 1 ;
  char * end = strchr ( start , ';
 ' ) ;
  assert ( end != NULL ) ;
  size_t len = end - start ;
- char b64 [ len + 1 ] ;
+ char * b64 = malloc ( len + 1 ) ;
+ if ( ! b64 ) return VLC_EGENERIC ;
  memcpy ( b64 , start , len ) ;
  b64 [ len ] = '\0' ;
  int i_max = rtp_mtu ( id ) - 6 ;
  uint8_t * p_orig , * p_data ;
  int i_data ;
  i_data = vlc_b64_decode_binary ( & p_orig , b64 ) ;
+ free ( b64 ) ;
  if ( i_data <= 9 ) {
  free ( p_orig ) ;
  return VLC_EGENERIC ;
  }
  p_data = p_orig + 9 ;
```

## reveal_clean_13238_10329
- **IDs**: `reveal:train:13238` -> `reveal:train:10329` | **func**: `vp9_rc_postencode_update` | **project**: `chrome` | **sim**: 0.9735 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13238
+++ reveal:train:10329
@@ -12,19 +12,20 @@
  else {
  if ( rc -> is_src_frame_alt_ref || ! ( cpi -> refresh_golden_frame || cpi -> refresh_alt_ref_frame ) || ( cpi -> use_svc && oxcf -> rc_mode == VPX_CBR ) ) {
  rc -> last_q [ INTER_FRAME ] = qindex ;
  rc -> avg_frame_qindex [ INTER_FRAME ] = ROUND_POWER_OF_TWO ( 3 * rc -> avg_frame_qindex [ INTER_FRAME ] + qindex , 2 ) ;
  rc -> ni_frames ++ ;
- rc -> tot_q += vp9_convert_qindex_to_q ( qindex ) ;
+ rc -> tot_q += vp9_convert_qindex_to_q ( qindex , cm -> bit_depth ) ;
  rc -> avg_q = rc -> tot_q / rc -> ni_frames ;
  rc -> ni_tot_qi += qindex ;
  rc -> ni_av_qi = rc -> ni_tot_qi / rc -> ni_frames ;
  }
  }
- if ( ( qindex < rc -> last_boosted_qindex ) || ( ( cpi -> static_mb_pct < 100 ) && ( ( cm -> frame_type == KEY_FRAME ) || cpi -> refresh_alt_ref_frame || ( cpi -> refresh_golden_frame && ! rc -> is_src_frame_alt_ref ) ) ) ) {
+ if ( ( qindex < rc -> last_boosted_qindex ) || ( ( ( cm -> frame_type == KEY_FRAME ) || cpi -> refresh_alt_ref_frame || ( cpi -> refresh_golden_frame && ! rc -> is_src_frame_alt_ref ) ) ) ) {
  rc -> last_boosted_qindex = qindex ;
  }
+ if ( cm -> frame_type == KEY_FRAME ) rc -> last_kf_qindex = qindex ;
  update_buffer_level ( cpi , rc -> projected_frame_size ) ;
  if ( cm -> frame_type != KEY_FRAME ) {
  rc -> rolling_target_bits = ROUND_POWER_OF_TWO ( rc -> rolling_target_bits * 3 + rc -> this_frame_target , 2 ) ;
  rc -> rolling_actual_bits = ROUND_POWER_OF_TWO ( rc -> rolling_actual_bits * 3 + rc -> projected_frame_size , 2 ) ;
  rc -> long_rolling_target_bits = ROUND_POWER_OF_TWO ( rc -> long_rolling_target_bits * 31 + rc -> this_frame_target , 5 ) ;
```

## reveal_clean_13245_15632
- **IDs**: `reveal:train:13245` -> `reveal:train:15632` | **func**: `_SCSUGetName` | **project**: `chrome` | **sim**: 0.9888 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static const char * _SCSUGetName ( const UConverter * cnv )`
- **after_sig**: `static const char * U_CALLCONV _SCSUGetName ( const UConverter * cnv )`
```diff
--- reveal:train:13245
+++ reveal:train:15632
@@ -1,6 +1,6 @@
-static const char * _SCSUGetName ( const UConverter * cnv ) {
+static const char * U_CALLCONV _SCSUGetName ( const UConverter * cnv ) {
  SCSUData * scsu = ( SCSUData * ) cnv -> extraInfo ;
  switch ( scsu -> locale ) {
  case l_ja : return "SCSU,locale=ja" ;
  default : return "SCSU" ;
  }
```

## reveal_clean_13287_5263
- **IDs**: `reveal:train:13287` -> `reveal:train:5263` | **func**: `cllc_decode_frame` | **project**: `debian` | **sim**: 0.9545 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13287
+++ reveal:train:5263
@@ -1,15 +1,13 @@
 static int cllc_decode_frame ( AVCodecContext * avctx , void * data , int * got_picture_ptr , AVPacket * avpkt ) {
  CLLCContext * ctx = avctx -> priv_data ;
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  uint8_t * src = avpkt -> data ;
  uint32_t info_tag , info_offset ;
  int data_size ;
  GetBitContext gb ;
  int coding_type , ret ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
- pic -> reference = 0 ;
  info_offset = 0 ;
  info_tag = AV_RL32 ( src ) ;
  if ( info_tag == MKTAG ( 'I' , 'N' , 'F' , 'O' ) ) {
  info_offset = AV_RL32 ( src + 4 ) ;
  if ( info_offset > UINT32_MAX - 8 || info_offset + 8 > avpkt -> size ) {
@@ -31,21 +29,21 @@
  coding_type = ( AV_RL32 ( src ) >> 8 ) & 0xFF ;
  av_log ( avctx , AV_LOG_DEBUG , "Frame coding type: %d\n" , coding_type ) ;
  switch ( coding_type ) {
  case 1 : case 2 : avctx -> pix_fmt = AV_PIX_FMT_RGB24 ;
  avctx -> bits_per_raw_sample = 8 ;
- ret = ff_get_buffer ( avctx , pic ) ;
+ ret = ff_get_buffer ( avctx , pic , 0 ) ;
  if ( ret < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "Could not allocate buffer.\n" ) ;
  return ret ;
  }
  ret = decode_rgb24_frame ( ctx , & gb , pic ) ;
  if ( ret < 0 ) return ret ;
  break ;
  case 3 : avctx -> pix_fmt = AV_PIX_FMT_ARGB ;
  avctx -> bits_per_raw_sample = 8 ;
- ret = ff_get_buffer ( avctx , pic ) ;
+ ret = ff_get_buffer ( avctx , pic , 0 ) ;
  if ( ret < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "Could not allocate buffer.\n" ) ;
  return ret ;
  }
  ret = decode_argb_frame ( ctx , & gb , pic ) ;
@@ -55,8 +53,7 @@
  return AVERROR_INVALIDDATA ;
  }
  pic -> key_frame = 1 ;
  pic -> pict_type = AV_PICTURE_TYPE_I ;
  * got_picture_ptr = 1 ;
- * ( AVFrame * ) data = * pic ;
  return avpkt -> size ;
  }
```

## reveal_clean_13290_16840
- **IDs**: `reveal:train:13290` -> `reveal:train:16840` | **func**: `jpc_qmfb_split_colres` | **project**: `debian` | **sim**: 0.9948 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:13290
+++ reveal:train:16840
@@ -9,11 +9,11 @@
  register int n ;
  register int i ;
  int m ;
  int hstartcol ;
  if ( bufsize > QMFB_SPLITBUFSIZE ) {
- if ( ! ( buf = jas_alloc2 ( bufsize , sizeof ( jpc_fix_t ) ) ) ) {
+ if ( ! ( buf = jas_alloc3 ( bufsize , numcols , sizeof ( jpc_fix_t ) ) ) ) {
  abort ( ) ;
  }
  }
  if ( numrows >= 2 ) {
  hstartcol = ( numrows + 1 - parity ) >> 1 ;
```

## reveal_clean_13302_17758
- **IDs**: `reveal:train:13302` -> `reveal:train:17758` | **func**: `vc1_mc_1mv` | **project**: `debian` | **sim**: 0.999 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:13302
+++ reveal:train:17758
@@ -8,12 +8,12 @@
  int v_edge_pos = s -> v_edge_pos >> v -> field_mode ;
  if ( ( ! v -> field_mode || ( v -> ref_field_type [ dir ] == 1 && v -> cur_field_type == 1 ) ) && ! v -> s . last_picture . f . data [ 0 ] ) return ;
  mx = s -> mv [ dir ] [ 0 ] [ 0 ] ;
  my = s -> mv [ dir ] [ 0 ] [ 1 ] ;
  if ( s -> pict_type == AV_PICTURE_TYPE_P ) {
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = mx ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = my ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = mx ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = my ;
  }
  uvmx = ( mx + ( ( mx & 3 ) == 3 ) ) >> 1 ;
  uvmy = ( my + ( ( my & 3 ) == 3 ) ) >> 1 ;
  v -> luma_mv [ s -> mb_x ] [ 0 ] = uvmx ;
  v -> luma_mv [ s -> mb_x ] [ 1 ] = uvmy ;
```

## reveal_clean_13353_16369
- **IDs**: `reveal:train:13353` -> `reveal:train:16369` | **func**: `ipvideo_decode_block_opcode_0xB` | **project**: `debian` | **sim**: 0.9636 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xB ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xB ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:13353
+++ reveal:train:16369
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xB ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xB ( IpvideoContext * s , AVFrame * frame ) {
  int y ;
  for ( y = 0 ;
  y < 8 ;
  y ++ ) {
  bytestream2_get_buffer ( & s -> stream_ptr , s -> pixel_ptr , 8 ) ;
```

## reveal_clean_13369_8776
- **IDs**: `reveal:train:13369` -> `reveal:train:8776` | **func**: `pcm_bluray_decode_frame` | **project**: `debian` | **sim**: 0.9991 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:13369
+++ reveal:train:8776
@@ -17,11 +17,11 @@
  bytestream2_init ( & gb , src , buf_size ) ;
  num_source_channels = FFALIGN ( avctx -> channels , 2 ) ;
  sample_size = ( num_source_channels * ( avctx -> sample_fmt == AV_SAMPLE_FMT_S16 ? 16 : 24 ) ) >> 3 ;
  samples = buf_size / sample_size ;
  frame -> nb_samples = samples ;
- if ( ( retval = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( retval = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return retval ;
  }
  dst16 = ( int16_t * ) frame -> data [ 0 ] ;
  dst32 = ( int32_t * ) frame -> data [ 0 ] ;
```

## reveal_clean_13437_3948
- **IDs**: `reveal:train:13437` -> `reveal:train:3948` | **func**: `xps_parse_gradient_stops` | **project**: `debian` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:13437
+++ reveal:train:3948
@@ -1,8 +1,8 @@
 static int xps_parse_gradient_stops ( xps_document * doc , char * base_uri , fz_xml * node , struct stop * stops , int maxcount ) {
  fz_colorspace * colorspace ;
- float sample [ 8 ] ;
+ float sample [ FZ_MAX_COLORS ] ;
  float rgb [ 3 ] ;
  int before , after ;
  int count ;
  int i ;
  maxcount -= 2 ;
```

## reveal_clean_13479_14445
- **IDs**: `reveal:train:13479` -> `reveal:train:14445` | **func**: `rd_pick_intra4x4block` | **project**: `chrome` | **sim**: 0.997 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:13479
+++ reveal:train:14445
@@ -15,11 +15,11 @@
  int idx , idy ;
  uint8_t best_dst [ 8 * 8 ] ;
  assert ( ib < 4 ) ;
  vpx_memcpy ( ta , a , sizeof ( ta ) ) ;
  vpx_memcpy ( tl , l , sizeof ( tl ) ) ;
- xd -> mi [ 0 ] -> mbmi . tx_size = TX_4X4 ;
+ xd -> mi [ 0 ] . src_mi -> mbmi . tx_size = TX_4X4 ;
  for ( mode = DC_PRED ;
  mode <= TM_PRED ;
  ++ mode ) {
  int64_t this_rd ;
  int ratey = 0 ;
@@ -39,12 +39,12 @@
  ++ idx ) {
  const int block = ib + idy * 2 + idx ;
  const uint8_t * const src = & src_init [ idx * 4 + idy * 4 * src_stride ] ;
  uint8_t * const dst = & dst_init [ idx * 4 + idy * 4 * dst_stride ] ;
  int16_t * const src_diff = raster_block_offset_int16 ( BLOCK_8X8 , block , p -> src_diff ) ;
- int16_t * const coeff = BLOCK_OFFSET ( x -> plane [ 0 ] . coeff , block ) ;
- xd -> mi [ 0 ] -> bmi [ block ] . as_mode = mode ;
+ tran_low_t * const coeff = BLOCK_OFFSET ( x -> plane [ 0 ] . coeff , block ) ;
+ xd -> mi [ 0 ] . src_mi -> bmi [ block ] . as_mode = mode ;
  vp9_predict_intra_block ( xd , block , 1 , TX_4X4 , mode , x -> skip_encode ? src : dst , x -> skip_encode ? src_stride : dst_stride , dst , dst_stride , idx , idy , 0 ) ;
  vp9_subtract_block ( 4 , 4 , src_diff , 8 , src , src_stride , dst , dst_stride ) ;
  if ( xd -> lossless ) {
  const scan_order * so = & vp9_default_scan_orders [ TX_4X4 ] ;
  vp9_fwht4x4 ( src_diff , coeff , 8 ) ;
```

## reveal_clean_13480_10447
- **IDs**: `reveal:train:13480` -> `reveal:train:10447` | **func**: `vp9_idct16x16_256_add_c` | **project**: `chrome` | **sim**: 0.9765 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct16x16_256_add_c ( const int16_t * input , uint8_t * dest , int stride )`
- **after_sig**: `void vp9_idct16x16_256_add_c ( const tran_low_t * input , uint8_t * dest , int stride )`
```diff
--- reveal:train:13480
+++ reveal:train:10447
@@ -1,10 +1,10 @@
-void vp9_idct16x16_256_add_c ( const int16_t * input , uint8_t * dest , int stride ) {
- int16_t out [ 16 * 16 ] ;
- int16_t * outptr = out ;
+void vp9_idct16x16_256_add_c ( const tran_low_t * input , uint8_t * dest , int stride ) {
+ tran_low_t out [ 16 * 16 ] ;
+ tran_low_t * outptr = out ;
  int i , j ;
- int16_t temp_in [ 16 ] , temp_out [ 16 ] ;
+ tran_low_t temp_in [ 16 ] , temp_out [ 16 ] ;
  for ( i = 0 ;
  i < 16 ;
  ++ i ) {
  idct16 ( input , outptr ) ;
  input += 16 ;
```

## reveal_clean_13522_5383
- **IDs**: `reveal:train:13522` -> `reveal:train:5383` | **func**: `parse_VariantColVector` | **project**: `debian` | **sim**: 0.9645 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (call_removed)
- **before_sig**: `static int parse_VariantColVector ( tvbuff_t * tvb , int offset , proto_tree * tree , guint64 base_address , gboolean is_64bit , struct CRowVariant * variant )`
- **after_sig**: `static int parse_VariantColVector ( tvbuff_t * tvb , int offset , proto_tree * tree , guint64 base_address , gboolean is_64bit , struct CRowVariant * variant , struct vtype_data * `
```diff
--- reveal:train:13522
+++ reveal:train:5383
@@ -1,13 +1,11 @@
-static int parse_VariantColVector ( tvbuff_t * tvb , int offset , proto_tree * tree , guint64 base_address , gboolean is_64bit , struct CRowVariant * variant ) {
+static int parse_VariantColVector ( tvbuff_t * tvb , int offset , proto_tree * tree , guint64 base_address , gboolean is_64bit , struct CRowVariant * variant , struct vtype_data * vt_list_type ) {
  guint32 i = 0 ;
  guint64 count = 0 ;
  int buf_offset = 0 ;
  proto_tree * sub_tree ;
- struct vtype_data * vt_list_type = vType_get_type ( ( enum vType ) ( variant -> vtype & 0x00FF ) ) ;
  wmem_strbuf_t * strbuf ;
- DISSECTOR_ASSERT ( vt_list_type != NULL ) ;
  offset = parse_CRowVariantArrayInfo ( tvb , offset , tree , is_64bit , variant ) ;
  if ( is_64bit ) {
  buf_offset = ( int ) ( variant -> content . array_vector . i64 . array_address - base_address ) ;
  count = variant -> content . array_vector . i64 . count ;
  }
```

## reveal_clean_13531_460
- **IDs**: `reveal:train:13531` -> `reveal:train:460` | **func**: `ksba_oid_to_str` | **project**: `debian` | **sim**: 0.9865 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13531
+++ reveal:train:460
@@ -17,10 +17,11 @@
  while ( ( buf [ n ] & 0x80 ) && ++ n < length ) {
  if ( ( val & valmask ) ) goto badoid ;
  val <<= 7 ;
  val |= buf [ n ] & 0x7f ;
  }
+ if ( val < 80 ) goto badoid ;
  val -= 80 ;
  sprintf ( p , "2.%lu" , val ) ;
  p += strlen ( p ) ;
  }
  for ( n ++ ;
```

## reveal_clean_13537_5161
- **IDs**: `reveal:train:13537` -> `reveal:train:5161` | **func**: `as_mysql_node_down` | **project**: `debian` | **sim**: 0.9795 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:13537
+++ reveal:train:5161
@@ -20,16 +20,15 @@
  query = xstrdup_printf ( "select state, reason from \"%s_%s\" where " "time_end=0 and node_name='%s';
 " , mysql_conn -> cluster_name , event_table , node_ptr -> name ) ;
  result = mysql_db_query_ret ( mysql_conn , query , 0 ) ;
  xfree ( query ) ;
  if ( ! result ) return SLURM_ERROR ;
- if ( reason ) my_reason = slurm_add_slash_to_quotes ( reason ) ;
- else my_reason = slurm_add_slash_to_quotes ( node_ptr -> reason ) ;
+ if ( reason ) my_reason = reason ;
+ else my_reason = node_ptr -> reason ;
  row = mysql_fetch_row ( result ) ;
  if ( row && ( node_ptr -> node_state == slurm_atoul ( row [ 0 ] ) ) && my_reason && row [ 1 ] && ! xstrcasecmp ( my_reason , row [ 1 ] ) ) {
  debug ( "as_mysql_node_down: no change needed %u == %s " "and %s == %s" , node_ptr -> node_state , row [ 0 ] , my_reason , row [ 1 ] ) ;
- xfree ( my_reason ) ;
  mysql_free_result ( result ) ;
  return SLURM_SUCCESS ;
  }
  mysql_free_result ( result ) ;
  debug2 ( "inserting %s(%s) with tres of '%s'" , node_ptr -> name , mysql_conn -> cluster_name , node_ptr -> tres_str ) ;
@@ -38,8 +37,7 @@
  xstrfmtcat ( query , "insert into \"%s_%s\" " "(node_name, state, tres, time_start, " "reason, reason_uid) " "values ('%s', %u, '%s', %ld, '%s', %u) " "on duplicate key update time_end=0;
 " , mysql_conn -> cluster_name , event_table , node_ptr -> name , node_ptr -> node_state , node_ptr -> tres_str , event_time , my_reason , reason_uid ) ;
  debug2 ( "%d(%s:%d) query\n%s" , mysql_conn -> conn , THIS_FILE , __LINE__ , query ) ;
  rc = mysql_db_query ( mysql_conn , query ) ;
  xfree ( query ) ;
- xfree ( my_reason ) ;
  return rc ;
  }
```

## reveal_clean_13640_7344
- **IDs**: `reveal:train:13640` -> `reveal:train:7344` | **func**: `parse_content_type` | **project**: `debian` | **sim**: 0.9571 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:13640
+++ reveal:train:7344
@@ -7,16 +7,20 @@
  rfc822_parser_init ( & parser , hdr -> full_value , hdr -> full_value_len , NULL ) ;
  rfc822_skip_lwsp ( & parser ) ;
  str = t_str_new ( 64 ) ;
  ret = rfc822_parse_content_type ( & parser , str ) ;
  ctx -> content_type = i_strdup ( str_c ( str ) ) ;
- if ( ret < 0 ) return ;
+ if ( ret < 0 ) {
+ rfc822_parser_deinit ( & parser ) ;
+ return ;
+ }
  rfc2231_parse ( & parser , & results ) ;
  for ( ;
  * results != NULL ;
  results += 2 ) {
  if ( strcasecmp ( results [ 0 ] , "charset" ) == 0 ) {
  ctx -> content_charset = i_strdup ( results [ 1 ] ) ;
  break ;
  }
  }
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## reveal_clean_13652_8445
- **IDs**: `reveal:train:13652` -> `reveal:train:8445` | **func**: `dissect_usb_ms_bulk` | **project**: `debian` | **sim**: 0.9899 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13652
+++ reveal:train:8445
@@ -14,10 +14,14 @@
  if ( ! usb_ms_conv_info ) {
  usb_ms_conv_info = wmem_new ( wmem_file_scope ( ) , usb_ms_conv_info_t ) ;
  usb_ms_conv_info -> itl = wmem_tree_new ( wmem_file_scope ( ) ) ;
  usb_ms_conv_info -> itlq = wmem_tree_new ( wmem_file_scope ( ) ) ;
  usb_conv_info -> class_data = usb_ms_conv_info ;
+ usb_conv_info -> class_data_type = USB_CONV_MASS_STORAGE ;
+ }
+ else if ( usb_conv_info -> class_data_type != USB_CONV_MASS_STORAGE ) {
+ return 0 ;
  }
  is_request = ( pinfo -> srcport == NO_ENDPOINT ) ;
  col_set_str ( pinfo -> cinfo , COL_PROTOCOL , "USBMS" ) ;
  col_clear ( pinfo -> cinfo , COL_INFO ) ;
  ti = proto_tree_add_protocol_format ( parent_tree , proto_usb_ms , tvb , 0 , - 1 , "USB Mass Storage" ) ;
```

## reveal_clean_13663_11098
- **IDs**: `reveal:train:13663` -> `reveal:train:11098` | **func**: `vp9_xform_quant_fp` | **project**: `chrome` | **sim**: 0.9934 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:13663
+++ reveal:train:11098
@@ -1,13 +1,13 @@
 void vp9_xform_quant_fp ( MACROBLOCK * x , int plane , int block , BLOCK_SIZE plane_bsize , TX_SIZE tx_size ) {
  MACROBLOCKD * const xd = & x -> e_mbd ;
  const struct macroblock_plane * const p = & x -> plane [ plane ] ;
  const struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
  const scan_order * const scan_order = & vp9_default_scan_orders [ tx_size ] ;
- int16_t * const coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
- int16_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * const coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
+ tran_low_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  uint16_t * const eob = & p -> eobs [ block ] ;
  const int diff_stride = 4 * num_4x4_blocks_wide_lookup [ plane_bsize ] ;
  int i , j ;
  const int16_t * src_diff ;
  txfrm_block_to_raster_xy ( plane_bsize , tx_size , block , & i , & j ) ;
```

## reveal_clean_13668_6421
- **IDs**: `reveal:train:13668` -> `reveal:train:6421` | **func**: `EVP_EncryptUpdate` | **project**: `debian` | **sim**: 0.9923 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:13668
+++ reveal:train:6421
@@ -22,11 +22,11 @@
  }
  i = ctx -> buf_len ;
  bl = ctx -> cipher -> block_size ;
  OPENSSL_assert ( bl <= ( int ) sizeof ( ctx -> buf ) ) ;
  if ( i != 0 ) {
- if ( i + inl < bl ) {
+ if ( bl - i > inl ) {
  memcpy ( & ( ctx -> buf [ i ] ) , in , inl ) ;
  ctx -> buf_len += inl ;
  * outl = 0 ;
  return 1 ;
  }
```

## reveal_clean_13685_11460
- **IDs**: `reveal:train:13685` -> `reveal:train:11460` | **func**: `encode_nonrd_sb_row` | **project**: `chrome` | **sim**: 0.9842 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:13685
+++ reveal:train:11460
@@ -10,12 +10,12 @@
  mi_col < tile -> mi_col_end ;
  mi_col += MI_BLOCK_SIZE ) {
  int dummy_rate = 0 ;
  int64_t dummy_dist = 0 ;
  const int idx_str = cm -> mi_stride * mi_row + mi_col ;
- MODE_INFO * * mi = cm -> mi_grid_visible + idx_str ;
- MODE_INFO * * prev_mi = cm -> prev_mi_grid_visible + idx_str ;
+ MODE_INFO * mi = cm -> mi + idx_str ;
+ MODE_INFO * prev_mi = ( cm -> prev_mip + cm -> mi_stride + 1 + idx_str ) -> src_mi ;
  BLOCK_SIZE bsize ;
  x -> in_static_area = 0 ;
  x -> source_variance = UINT_MAX ;
  vp9_zero ( x -> pred_mv ) ;
  switch ( sf -> partition_search_type ) {
```

## reveal_clean_13689_3222
- **IDs**: `reveal:train:13689` -> `reveal:train:3222` | **func**: `del_edge_h` | **project**: `debian` | **sim**: 0.9902 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:13689
+++ reveal:train:3222
@@ -5,11 +5,11 @@
  node_t * from , * to ;
  if ( sscanf ( c -> buffer , "%*d %*x " MAX_STRING " " MAX_STRING , from_name , to_name ) != 2 ) {
  logger ( LOG_ERR , "Got bad %s from %s (%s)" , "DEL_EDGE" , c -> name , c -> hostname ) ;
  return false ;
  }
- if ( ! check_id ( from_name ) || ! check_id ( to_name ) ) {
+ if ( ! check_id ( from_name ) || ! check_id ( to_name ) || ! strcmp ( from_name , to_name ) ) {
  logger ( LOG_ERR , "Got bad %s from %s (%s): %s" , "DEL_EDGE" , c -> name , c -> hostname , "invalid name" ) ;
  return false ;
  }
  if ( seen_request ( c -> buffer ) ) {
  return true ;
```

## reveal_clean_13697_14296
- **IDs**: `reveal:train:13697` -> `reveal:train:14296` | **func**: `vmxnet_tx_pkt_parse_headers` | **project**: `debian` | **sim**: 0.9066 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (size_clamped)
```diff
--- reveal:train:13697
+++ reveal:train:14296
@@ -5,16 +5,24 @@
  uint16_t l3_proto ;
  assert ( pkt ) ;
  l2_hdr = & pkt -> vec [ VMXNET_TX_PKT_L2HDR_FRAG ] ;
  l3_hdr = & pkt -> vec [ VMXNET_TX_PKT_L3HDR_FRAG ] ;
  bytes_read = iov_to_buf ( pkt -> raw , pkt -> raw_frags , 0 , l2_hdr -> iov_base , ETH_MAX_L2_HDR_LEN ) ;
- if ( bytes_read < ETH_MAX_L2_HDR_LEN ) {
+ if ( bytes_read < sizeof ( struct eth_header ) ) {
  l2_hdr -> iov_len = 0 ;
  return false ;
  }
- else {
- l2_hdr -> iov_len = eth_get_l2_hdr_length ( l2_hdr -> iov_base ) ;
+ l2_hdr -> iov_len = sizeof ( struct eth_header ) ;
+ switch ( be16_to_cpu ( PKT_GET_ETH_HDR ( l2_hdr -> iov_base ) -> h_proto ) ) {
+ case ETH_P_VLAN : l2_hdr -> iov_len += sizeof ( struct vlan_header ) ;
+ break ;
+ case ETH_P_DVLAN : l2_hdr -> iov_len += 2 * sizeof ( struct vlan_header ) ;
+ break ;
+ }
+ if ( bytes_read < l2_hdr -> iov_len ) {
+ l2_hdr -> iov_len = 0 ;
+ return false ;
  }
  l3_proto = eth_get_l3_proto ( l2_hdr -> iov_base , l2_hdr -> iov_len ) ;
  switch ( l3_proto ) {
  case ETH_P_IP : l3_hdr -> iov_base = g_malloc ( ETH_MAX_IP4_HDR_LEN ) ;
  bytes_read = iov_to_buf ( pkt -> raw , pkt -> raw_frags , l2_hdr -> iov_len , l3_hdr -> iov_base , sizeof ( struct ip_header ) ) ;
```

## reveal_clean_13701_15125
- **IDs**: `reveal:train:13701` -> `reveal:train:15125` | **func**: `cdxl_decode_ham8` | **project**: `debian` | **sim**: 0.9792 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void cdxl_decode_ham8 ( CDXLVideoContext * c )`
- **after_sig**: `static void cdxl_decode_ham8 ( CDXLVideoContext * c , AVFrame * frame )`
```diff
--- reveal:train:13701
+++ reveal:train:15125
@@ -1,12 +1,12 @@
-static void cdxl_decode_ham8 ( CDXLVideoContext * c ) {
+static void cdxl_decode_ham8 ( CDXLVideoContext * c , AVFrame * frame ) {
  AVCodecContext * avctx = c -> avctx ;
  uint32_t new_palette [ 64 ] , r , g , b ;
  uint8_t * ptr , * out , index , op ;
  int x , y ;
  ptr = c -> new_video ;
- out = c -> frame . data [ 0 ] ;
+ out = frame -> data [ 0 ] ;
  import_palette ( c , new_palette ) ;
  import_format ( c , avctx -> width , c -> new_video ) ;
  for ( y = 0 ;
  y < avctx -> height ;
  y ++ ) {
@@ -31,8 +31,8 @@
  case 3 : g = ( index << 10 ) | ( g & ( 3 << 8 ) ) ;
  break ;
  }
  AV_WL24 ( out + x * 3 , r | g | b ) ;
  }
- out += c -> frame . linesize [ 0 ] ;
+ out += frame -> linesize [ 0 ] ;
  }
  }
```

## reveal_clean_13717_1479
- **IDs**: `reveal:train:13717` -> `reveal:train:1479` | **func**: `parse_wbxml_attribute_list` | **project**: `debian` | **sim**: 0.9873 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13717
+++ reveal:train:1479
@@ -1,14 +1,15 @@
 static guint32 parse_wbxml_attribute_list ( proto_tree * tree , tvbuff_t * tvb , guint32 offset , guint32 str_tbl , guint8 level , guint8 * codepage_attr ) {
  guint32 tvb_len = tvb_reported_length ( tvb ) ;
- guint32 off = offset ;
+ guint32 off = offset , last_off ;
  guint32 len ;
  guint str_len ;
  guint32 ent ;
  guint32 idx ;
  guint8 peek ;
  DebugLog ( ( "parse_wbxml_attr (level = %u, offset = %u)\n" , level , offset ) ) ;
+ last_off = off ;
  while ( off < tvb_len ) {
  peek = tvb_get_guint8 ( tvb , off ) ;
  DebugLog ( ( "ATTR: (top of while) level = %3u, peek = 0x%02X, " "off = %u, tvb_len = %u\n" , level , peek , off , tvb_len ) ) ;
  if ( ( peek & 0x3F ) < 5 ) switch ( peek ) {
  case 0x00 : * codepage_attr = tvb_get_guint8 ( tvb , off + 1 ) ;
@@ -72,9 +73,13 @@
  else {
  proto_tree_add_text ( tree , tvb , off , 1 , " %3d | Attr | A %3d " "| Known attrStart 0x%02X " "| %sattrStart_0x%02X" , level , * codepage_attr , peek & 0x7f , Indent ( level ) , peek ) ;
  off ++ ;
  }
  }
+ if ( off < last_off ) {
+ THROW ( ReportedBoundsError ) ;
+ }
+ last_off = off ;
  }
  DebugLog ( ( "ATTR: level = %u, Return: len = %u (end of function body)\n" , level , off - offset ) ) ;
  return ( off - offset ) ;
  }
```

## reveal_clean_13729_9667
- **IDs**: `reveal:train:13729` -> `reveal:train:9667` | **func**: `_slurm_rpc_allocate_resources` | **project**: `debian` | **sim**: 0.9689 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:13729
+++ reveal:train:9667
@@ -10,10 +10,11 @@
  ;
  slurmctld_lock_t job_write_lock = {
  READ_LOCK , WRITE_LOCK , WRITE_LOCK , READ_LOCK , READ_LOCK }
  ;
  uid_t uid = g_slurm_auth_get_uid ( msg -> auth_cred , slurmctld_config . auth_info ) ;
+ gid_t gid = g_slurm_auth_get_gid ( msg -> auth_cred , slurmctld_config . auth_info ) ;
  int immediate = job_desc_msg -> immediate ;
  bool do_unlock = false ;
  bool reject_job = false ;
  struct job_record * job_ptr = NULL ;
  uint16_t port ;
@@ -24,13 +25,13 @@
  info ( "Submissions disabled on system" ) ;
  error_code = ESLURM_SUBMISSIONS_DISABLED ;
  reject_job = true ;
  goto send_msg ;
  }
- if ( ( uid != job_desc_msg -> user_id ) && ( ! validate_slurm_user ( uid ) ) ) {
- error_code = ESLURM_USER_ID_MISSING ;
- error ( "Security violation, RESOURCE_ALLOCATE from uid=%d" , uid ) ;
+ if ( ( error_code = _valid_id ( "REQUEST_RESOURCE_ALLOCATION" , job_desc_msg , uid , gid ) ) ) {
+ reject_job = true ;
+ goto send_msg ;
  }
  debug2 ( "sched: Processing RPC: REQUEST_RESOURCE_ALLOCATION from uid=%d" , uid ) ;
  if ( ( job_desc_msg -> alloc_node == NULL ) || ( job_desc_msg -> alloc_node [ 0 ] == '\0' ) ) {
  error_code = ESLURM_INVALID_NODE_NAME ;
  error ( "REQUEST_RESOURCE_ALLOCATE lacks alloc_node from uid=%d" , uid ) ;
```

## reveal_clean_13753_1819
- **IDs**: `reveal:train:13753` -> `reveal:train:1819` | **func**: `vp9_encode_sb` | **project**: `chrome` | **sim**: 0.9572 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:13753
+++ reveal:train:1819
@@ -1,13 +1,15 @@
 void vp9_encode_sb ( MACROBLOCK * x , BLOCK_SIZE bsize ) {
  MACROBLOCKD * const xd = & x -> e_mbd ;
  struct optimize_ctx ctx ;
- MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  struct encode_b_args arg = {
  x , & ctx , & mbmi -> skip }
  ;
  int plane ;
+ mbmi -> skip = 1 ;
+ if ( x -> skip ) return ;
  for ( plane = 0 ;
  plane < MAX_MB_PLANE ;
  ++ plane ) {
  if ( ! x -> skip_recode ) vp9_subtract_plane ( x , bsize , plane ) ;
  if ( x -> optimize && ( ! x -> skip_recode || ! x -> skip_optimize ) ) {
```

## reveal_clean_13761_3382
- **IDs**: `reveal:train:13761` -> `reveal:train:3382` | **func**: `dissect_q931_ie_cs0` | **project**: `debian` | **sim**: 0.9787 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:13761
+++ reveal:train:3382
@@ -1,4 +1,4 @@
 static int dissect_q931_ie_cs0 ( tvbuff_t * tvb , packet_info * pinfo , proto_tree * tree , void * data _U_ ) {
- dissect_q931_IEs ( tvb , pinfo , NULL , tree , FALSE , 0 , 0 ) ;
+ dissect_q931_IEs ( tvb , pinfo , NULL , tree , FALSE , 0 , 0 , NULL ) ;
  return tvb_captured_length ( tvb ) ;
  }
```

## reveal_clean_13780_2680
- **IDs**: `reveal:train:13780` -> `reveal:train:2680` | **func**: `gtkui_inject_user` | **project**: `debian` | **sim**: 0.9263 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:13780
+++ reveal:train:2680
@@ -1,7 +1,7 @@
 static void gtkui_inject_user ( int side ) {
  size_t len ;
- len = strescape ( injectbuf , injectbuf ) ;
+ len = strescape ( injectbuf , injectbuf , strlen ( injectbuf ) + 1 ) ;
  if ( side == 1 || side == 2 ) {
  user_inject ( injectbuf , len , curr_conn , side ) ;
  }
  }
```
